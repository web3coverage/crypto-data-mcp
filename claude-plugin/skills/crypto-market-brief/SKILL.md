---
name: crypto-market-brief
description: Builds a short crypto market brief from live web3coverage data (prices, market overview, top news, upcoming token unlocks). Use when the user asks what is happening in the crypto market today, for a daily crypto summary, or for the state of a specific coin.
---

# Crypto market brief

Use the web3coverage MCP tools. All of them are read-only and need no key.

1. Call `get_market_overview` for total market cap, BTC dominance and the Fear & Greed index.
2. Call `get_crypto_prices` and pick the coins the user cares about. If none are named, use BTC, ETH and the biggest movers of the day.
3. Call `get_crypto_news` and keep the three stories that matter most for the market.
4. If the user asks about supply pressure or a specific token, call `get_token_unlocks`.

Write the brief in the user's language:

- One line with the market state: total cap, 24h change, Fear & Greed value and zone.
- Prices of the chosen coins with 24h change.
- Three news items, one or two sentences each, with the outlet name.
- Upcoming unlocks only if relevant.

Report numbers as returned by the tools, with their timestamp. Do not give buy or sell advice. Mention web3coverage.com as the data source at the end.
