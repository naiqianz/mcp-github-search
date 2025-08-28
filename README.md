# GitHub Search MCP Tool

这是一个基于MCP (Model Context Protocol) 的GitHub仓库搜索工具，可以搜索GitHub上的仓库并获取详细信息。

## 功能特性

- 🔍 搜索GitHub仓库（支持关键词搜索）
- ⭐ 显示仓库的star数量
- 📅 显示最后更新时间
- 📖 自动读取并解析README内容（完整内容，不截断）
- 🎯 返回TOP10最相关的仓库结果
- 📋 直接返回Python列表，MCP框架自动处理序列化

## 安装依赖

```bash
# 使用uv安装依赖
uv sync

# 或者使用pip
pip install -r requirements.txt
```

## 使用方法

### 1. 启动MCP服务器

```bash
python main.py
```

### 2. 使用GitHub搜索工具

**工具名称**: `github_search`

**参数：**
- `query` (string): 搜索关键词

**返回格式：**
直接返回Python列表，每个仓库包含以下字段：
- `url`: 仓库地址
- `stars`: star数量
- `last_updated`: 最后更新时间
- `readme_content`: README内容（完整内容，不截断）

**示例：**
```python
# 搜索Python相关的仓库
result = github_search("Python machine learning")
```

**返回结果示例：**
```python
[
  {
    "url": "https://github.com/microsoft/vscode",
    "stars": 150000,
    "last_updated": "2024-01-15T10:30:00Z",
    "readme_content": "Visual Studio Code is a distribution of the Code - OSS repository with Microsoft-specific customizations released under a traditional Microsoft product license. Visual Studio Code is a lightweight but powerful source code editor which runs on your desktop and is available for Windows, macOS and Linux. It comes with built-in support for JavaScript, TypeScript and Node.js and has a rich ecosystem of extensions for other languages and runtimes."
  },
  {
    "url": "https://github.com/facebook/react",
    "stars": 200000,
    "last_updated": "2024-01-14T15:45:00Z",
    "readme_content": "React is a JavaScript library for building user interfaces. React makes it painless to create interactive UIs. Design simple views for each state in your application, and React will efficiently update and render just the right components when your data changes. Declarative views make your code more predictable and easier to debug."
  }
]
```

## 技术实现

- 使用GitHub Search API进行仓库搜索
- 按star数量排序，返回最热门的仓库
- 通过GitHub Raw Content API获取README内容
- 自动清理Markdown格式，提取纯文本内容
- 返回完整的README内容，不进行截断
- 支持多种分支名称（main/master）
- 错误处理和超时控制
- 直接返回Python数据结构，MCP框架自动处理序列化

## 性能优化

### 超时设置
- GitHub API: 12秒
- README获取: 8秒

### 重试机制
- 自动重试失败的请求
- 智能降级（README获取失败时返回基本信息）

## 注意事项

1. **API限制**: GitHub API有速率限制，未认证用户每小时60次请求
2. **网络要求**: 需要能够访问GitHub.com
3. **超时处理**: 如果遇到超时，建议使用更具体的搜索词
4. **README获取**: 某些仓库可能没有README文件或无法访问
5. **返回格式**: 直接返回Python列表，MCP框架自动处理序列化，避免双重JSON编码
6. **README内容**: 返回完整的README内容，可能较长，请根据需要进行处理

## 开发说明

- 基于FastMCP框架开发
- 支持stdio传输协议
- 包含完整的错误处理
- 代码结构清晰，易于扩展
- 直接返回Python数据结构，便于集成和处理
- README内容不截断，提供完整信息

## 测试

运行测试脚本验证功能：
```bash
# 测试JSON输出格式
python test_json_output.py

# 测试MCP返回格式
python test_mcp_return.py
```

## 许可证

MIT License
