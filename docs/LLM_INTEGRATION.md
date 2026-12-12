# H-1B Job Search MCP client integration

[简体中文](LLM_INTEGRATION.zh-CN.md) · [Project README](../README.md)

## Connect over Streamable HTTP

Start the service with the [local development instructions](../README.md#local-development)
or use your deployed instance. The endpoint is `http://127.0.0.1:8000/mcp`
locally and `https://<your-host>/mcp` when hosted. `src/server.py` serves MCP
over HTTP. A client that accepts only stdio needs a bridge that forwards
its MCP messages to that HTTP endpoint.

### Claude Desktop

Use the client's HTTP connector or a compatible local bridge. After connecting,
call `get_available_data` to check that the client can discover and call tools.

### Cursor IDE

In Cursor's MCP settings, add a Streamable HTTP server using the deployed or
local `/mcp` URL. Reload the server and confirm that the tool list appears.

### ChatGPT/OpenAI

For an integration that accepts MCP servers directly, provide the hosted
`/mcp` URL. If your integration expects an OpenAPI action, implement an HTTP
adapter that forwards action inputs to the MCP tools. The
[OpenAPI example](../config/openai_config.json) describes adapter routes.

### Google Gemini

Connect through an MCP-capable host, or use a function adapter that forwards
tool arguments to the service and returns the MCP tool result. The
[function declaration example](../config/gemini_config.json) describes the
inputs for common calls.

### Interaction Poke

Use your hosted `/mcp` URL in the client connection settings. The
[configuration example](../config/poke_config.json) lists common tool inputs.

## Check the connection

1. Call `get_available_data` and inspect `latest_period` and `loaded_period`.
2. Ask for historical software engineer records in California above a wage
   threshold. Check that the assistant calls `search_h1b_jobs` with the job
   title, state and minimum wage you supplied.
3. Call `get_company_stats` for an employer. Omit both period parameters for
   the latest available snapshot or supply both `year` and `quarter`.
4. Call `get_company_sponsorship_trend`. Use `display_label` and
   `lca_case_count` to display fiscal-year-to-date determinations. Keep
   `missing_periods` as gaps. See the [snapshot guide](../USAGE_GUIDE.md#trend-analysis).

## Troubleshooting

- If the tool list fails, check the `/mcp` suffix and make sure the client uses
  Streamable HTTP. Try the same URL with MCP Inspector.
- If the service is reachable but data loading fails, check `/health` and the
  server logs. The endpoint can return HTTP 200 with `degraded` while the cache
  warms. Check the selected fiscal year and quarter and verify available disk
  capacity. [Service architecture](memory-architecture.md)
- If an adapter call returns 404, check whether the client is using the
  adapter's URL for the OpenAPI routes and the MCP server's URL for MCP calls.
