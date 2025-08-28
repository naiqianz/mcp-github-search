from mcp.server.fastmcp import FastMCP
import requests
import re
from typing import List, Dict, Any
import json
import time

mcp = FastMCP("github_search_mcp", port=3002, host="0.0.0.0", debug=True)

def get_readme_content(owner: str, repo: str, max_retries: int = 2) -> str:
    """获取仓库README内容，带重试机制"""
    readme_urls = [
        f"https://raw.githubusercontent.com/{owner}/{repo}/main/README.md",
        f"https://raw.githubusercontent.com/{owner}/{repo}/master/README.md",
        f"https://raw.githubusercontent.com/{owner}/{repo}/main/readme.md",
        f"https://raw.githubusercontent.com/{owner}/{repo}/master/readme.md"
    ]
    
    for attempt in range(max_retries + 1):
        try:
            for readme_url in readme_urls:
                response = requests.get(readme_url, timeout=8)  # 减少超时时间
                if response.status_code == 200:
                    content = response.text
                    # 清理Markdown格式，保留纯文本
                    content = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', content)
                    content = re.sub(r'^#+\s+', '', content, flags=re.MULTILINE)
                    content = re.sub(r'```[\s\S]*?```', '', content)
                    content = re.sub(r'`([^`]+)`', r'\1', content)
                    content = re.sub(r'<[^>]+>', '', content)
                    content = re.sub(r'\s+', ' ', content).strip()
                    
                    # 返回完整的README内容，不截断
                    return content
            
            # 如果所有URL都失败，返回默认信息
            return "README内容无法获取"
            
        except requests.exceptions.Timeout:
            if attempt < max_retries:
                time.sleep(0.5)  # 短暂等待后重试
                continue
            return "README获取超时"
        except Exception as e:
            if attempt < max_retries:
                time.sleep(0.5)
                continue
            return f"README获取失败: {str(e)[:50]}"
    
    return "README内容无法获取"

@mcp.tool()
def github_search(query: str) -> List[Dict[str, Any]]:
    """
    搜索GitHub仓库
    
    Args:
        query: 搜索关键词
        
    Returns:
        返回仓库列表，每个仓库包含url、stars、last_updated、readme_content字段
    """
    try:
        # GitHub Search API endpoint
        api_url = "https://api.github.com/search/repositories"
        
        # 设置请求参数
        params = {
            'q': query,
            'sort': 'stars',
            'order': 'desc',
            'per_page': 10
        }
        
        # 发送请求到GitHub API
        headers = {
            'User-Agent': 'MCP-GitHub-Search-Tool/1.0',
            'Accept': 'application/vnd.github.v3+json'
        }
        
        # 减少超时时间，避免MCP超时
        response = requests.get(api_url, params=params, headers=headers, timeout=12)
        
        if response.status_code != 200:
            return []
        
        data = response.json()
        repositories = data.get('items', [])
        
        if not repositories:
            return []
        
        # 构建结果列表
        result = []
        
        for repo in repositories:
            repo_name = repo['full_name']
            repo_url = repo['html_url']
            stars = repo['stargazers_count']
            last_updated = repo.get('updated_at', '')
            description = repo.get('description', '无描述')
            language = repo.get('language', '未知')
            
            # 解析owner和repo名称
            owner, repo_short = repo_name.split('/', 1)
            
            # 获取README内容（快速模式）
            readme_content = get_readme_content(owner, repo_short, max_retries=1)
            
            # 构建每个仓库的数据
            repo_data = {
                "url": repo_url,
                "stars": stars,
                "last_updated": last_updated,
                "readme_content": readme_content
            }
            
            result.append(repo_data)
        
        # 直接返回Python列表，让MCP框架自动序列化
        return result
        
    except requests.exceptions.Timeout:
        return []
    except requests.exceptions.RequestException as e:
        return []
    except Exception as e:
        return []

def main():
    """Main entry point for the MCP server"""
    mcp.run(transport='stdio')

if __name__ == "__main__":
    main()
