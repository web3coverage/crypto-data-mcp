# Installing the web3coverage crypto data MCP server

This is a remote MCP server. Nothing to install or build, and no API key is needed.

Add this to the MCP settings (cline_mcp_settings.json):

```json
{
  "mcpServers": {
    "web3coverage": {
      "type": "streamableHttp",
      "url": "https://web3coverage.com/mcp"
    }
  }
}
```

Then restart the MCP servers. Five read-only tools become available: get_crypto_prices, get_market_overview, get_crypto_news, get_token_unlocks, get_airdrops.

Limit: 120 requests per 10 minutes per IP. Data source: https://web3coverage.com
