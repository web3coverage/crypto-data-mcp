# web3coverage crypto data MCP server

Free, read-only crypto market data for AI assistants: prices, market overview, news, token unlocks and airdrops. Remote MCP server over Streamable HTTP. No API key, no sign-up, nothing to install.

Endpoint: `https://web3coverage.com/mcp`

Official MCP Registry name: `com.web3coverage/crypto-data`

Also listed in the [Claude connector directory](https://claude.ai/directory/connectors/web3coverage-crypto-data) and the [TensorBlock MCP index](https://tensorblock.co/mcp/servers/github-web3coverage-crypto-data-mcp-2466ef83).

## Connect in a minute

Claude Code:

```bash
claude mcp add --transport http web3coverage https://web3coverage.com/mcp
```

Claude on the web and desktop: add the connector from the [Claude directory](https://claude.ai/directory/connectors/web3coverage-crypto-data).

Gemini CLI:

```bash
gemini extensions install https://github.com/web3coverage/crypto-data-mcp
```

Cursor, VS Code and other clients that support remote MCP servers:

```json
{
  "mcpServers": {
    "web3coverage": {
      "url": "https://web3coverage.com/mcp"
    }
  }
}
```

Clients that only run local servers can use `mcp-remote`:

```json
{
  "mcpServers": {
    "web3coverage": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://web3coverage.com/mcp"]
    }
  }
}
```

Then ask your assistant something like "How is the crypto market today?" or "Which token unlocks are due this week?".

## Tools

| Tool | What it returns | Parameters |
|:---|:---|:---|
| `get_crypto_prices` | Price, 1h, 24h, 7d and 30d change, market cap and volume for the top 100 coins | `symbols` (up to 50 tickers) or `limit` (1 to 100) |
| `get_market_overview` | Total market cap, BTC and ETH dominance, Fear and Greed index, top gainers | none |
| `get_crypto_news` | Latest crypto stories with short summaries from about 30 outlets | `lang` (`en` or `ru`), `query`, `limit` (1 to 30) |
| `get_token_unlocks` | Upcoming token unlocks with value and share of supply | `days` (1 to 60), `limit` (1 to 50) |
| `get_airdrops` | Open and announced airdrops, each checked against the project's own site | `include_ended` |

Every answer links back to the source page on [web3coverage.com](https://web3coverage.com/en?utm_source=github&utm_medium=bio&utm_campaign=mcp).

## Example

No client at hand? The server answers plain JSON-RPC:

```bash
curl -s https://web3coverage.com/mcp \
  -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_market_overview","arguments":{}}}'
```

The answer on 27 December 2026, shortened:

```json
{
  "updated_utc": "2026-12-27T17:21:54.652Z",
  "total_market_cap_usd": 1802685416738,
  "volume_24h_usd": 42254844080,
  "btc_dominance_pct": 55.3,
  "eth_dominance_pct": 10.83,
  "fear_greed_index": 16,
  "top_gainers_24h": [
    {
      "symbol": "TAO",
      "name": "Bittensor",
      "price_usd": 184.48,
      "change_24h_pct": 4.02,
      "change_7d_pct": 8.71,
      "url": "https://web3coverage.com/en/coin/bittensor"
    }
  ]
}
```

A full script that prints a short market brief: [examples/market_brief.py](examples/market_brief.py).

## Limits

Free to use with a fair-use limit of 120 requests per 10 minutes per IP address. Data is for information only.

## Data

Prices and news update every few minutes, unlocks and airdrops several times a day. Open datasets: [web3-open-data](https://github.com/web3coverage/web3-open-data).

Contact: ads@web3coverage.com

## Live snapshot

Updated every 6 hours by [crypto-market-action](https://github.com/marketplace/actions/crypto-market-snapshot), a GitHub Action built on this endpoint.

<!-- CRYPTO:START -->
| Coin | Price | 24h | 7d |
|---|---:|---:|---:|
| [BTC](https://web3coverage.com/en/coin/bitcoin?utm_source=github&utm_medium=addon&utm_campaign=action) | $46,971 | -4.96% | -4.63% |
| [ETH](https://web3coverage.com/en/coin/ethereum?utm_source=github&utm_medium=addon&utm_campaign=action) | $1,526 | -5.63% | -3.02% |
| [SOL](https://web3coverage.com/en/coin/solana?utm_source=github&utm_medium=addon&utm_campaign=action) | $57.48 | -5.56% | -4.19% |
| [BNB](https://web3coverage.com/en/coin/bnb?utm_source=github&utm_medium=addon&utm_campaign=action) | $447.72 | -3.42% | -3.83% |
| [XRP](https://web3coverage.com/en/coin/xrp?utm_source=github&utm_medium=addon&utm_campaign=action) | $0.7200 | -3.79% | -10.37% |

Market cap $1.71T · BTC dominance 54.87% · Fear and Greed 12 (Extreme fear)

Updated 2027-01-02 13:08 UTC · Data: [web3coverage](https://web3coverage.com/en/charts?utm_source=github&utm_medium=addon&utm_campaign=action)
<!-- CRYPTO:END -->
