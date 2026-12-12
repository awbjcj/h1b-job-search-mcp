# 连接 H-1B Job Search MCP

[English](LLM_INTEGRATION.md) · [项目主页](../README.zh-CN.md)

## 支持 Streamable HTTP 的客户端

启动服务后，把客户端连接到服务的 `/mcp` 端点。本机默认地址为 `http://127.0.0.1:8000/mcp`，远程使用部署提供的 HTTPS 地址。Claude Desktop 可以通过支持 HTTP 的连接方式或兼容的本地桥接工具访问服务。使用 Cursor 时，在 MCP 设置中添加该 HTTP 地址，重新加载后检查工具列表。

服务的 `src/server.py` 入口会启动 HTTP 监听。只接受 stdio 的客户端需要能够转发 MCP 流量的桥接工具。可以先用 MCP Inspector 连接相同的 URL，再检查客户端配置。[本地启动与测试](../README.md#local-development)

## 使用函数工具或自建适配器

直接支持 MCP 的客户端可以发现和调用服务提供的工具。如果平台要求 OpenAPI 或函数声明，需要适配器把调用转发到 MCP 工具。仓库中的 [OpenAI](../config/openai_config.json)、[Gemini](../config/gemini_config.json) 和 [Poke](../config/poke_config.json) 文件提供参数配置示例。

## 验证连接和统计口径

1. 调用 `get_available_data`，确认返回的 `latest_period` 和 `loaded_period`。
2. 调用 `get_company_stats` 查看一家公司的披露数据。可同时提供 `year` 和 `quarter` 选择披露快照。
3. 调用 `get_company_sponsorship_trend`。保留 `display_label`、`lca_case_count` 和 `missing_periods`。财年累计的数据展示方法见[中文使用指南](../USAGE_GUIDE.zh-CN.md#如何看财年累计数据)。

如果 `/health` 显示 `degraded`，服务已经启动，披露数据仍待加载。若工具列表或调用失败，先检查访问地址是否以 `/mcp` 结尾、客户端传输是否为 Streamable HTTP，以及服务日志。
