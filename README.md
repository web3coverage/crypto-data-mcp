# web3coverage crypto data MCP server

Free, read-only crypto market data for AI assistants. Remote MCP server, Streamable HTTP, no API key and no sign-up.

Endpoint: `https://web3coverage.com/mcp`

Official MCP Registry name: `com.web3coverage/crypto-data`

## Tools

| Tool | What it returns |
|:---|:---|
| `get_crypto_prices` | Prices and 24h change for the top 100 coins |
| `get_market_overview` | Total market cap, BTC dominance, Fear & Greed index |
| `get_crypto_news` | Latest crypto stories with short summaries from about 30 outlets |
| `get_token_unlocks` | Upcoming token unlocks with value and share of supply |
| `get_airdrops` | Open and announced airdrops, each checked against the project's own site |

Every answer links back to the source page on [web3coverage.com](https://web3coverage.com/en?utm_source=mcp&utm_medium=bio&utm_campaign=github).

## Connect

Claude Desktop, Cursor and other clients that support remote MCP servers:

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
| [BTC](https://web3coverage.com/en/coin/bitcoin?utm_source=github&utm_medium=addon&utm_campaign=action) | $47,131 | -0.70% | +6.70% |
| [ETH](https://web3coverage.com/en/coin/ethereum?utm_source=github&utm_medium=addon&utm_campaign=action) | $1,529 | +0.15% | +12.10% |
| [SOL](https://web3coverage.com/en/coin/solana?utm_source=github&utm_medium=addon&utm_campaign=action) | $59.05 | -0.40% | +8.69% |
| [BNB](https://web3coverage.com/en/coin/bnb?utm_source=github&utm_medium=addon&utm_campaign=action) | $453.39 | -0.54% | +5.19% |
| [XRP](https://web3coverage.com/en/coin/xrp?utm_source=github&utm_medium=addon&utm_campaign=action) | $0.7742 | +0.36% | +5.35% |

Market cap $1.72T · BTC dominance 54.83% · Fear and Greed 13 (Extreme fear)

Updated 2026-12-24 01:23 UTC · Data: [web3coverage](https://web3coverage.com/en/charts?utm_source=github&utm_medium=addon&utm_campaign=action)
<!-- CRYPTO:END -->
