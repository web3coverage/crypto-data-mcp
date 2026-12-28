#!/usr/bin/env python3
"""A short crypto market brief from the free web3coverage MCP endpoint.

No API key, no packages (Python 3.9+):

    python3 examples/market_brief.py
"""
import json
import urllib.request

ENDPOINT = "https://web3coverage.com/mcp"


def call(tool, **arguments):
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": arguments}}
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(body).encode(),
        headers={"content-type": "application/json", "accept": "application/json", "user-agent": "web3coverage-example"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)["result"]
    if result.get("isError"):
        raise RuntimeError(result["content"][0]["text"])
    return result["structuredContent"]


def main():
    market = call("get_market_overview")
    print(f"Market cap ${market['total_market_cap_usd'] / 1e12:.2f}T, "
          f"BTC dominance {market['btc_dominance_pct']}%, Fear and Greed {market['fear_greed_index']}")

    print("\nBiggest unlocks in the next 7 days")
    for unlock in call("get_token_unlocks", days=7, limit=3)["unlocks"]:
        print(f"  {unlock['date_utc'][:10]}  {unlock['token']}  ${unlock['value_usd'] / 1e6:.1f}M")

    print("\nLatest headlines")
    for item in call("get_crypto_news", limit=5)["items"]:
        print(f"  {item['headline']} ({item['outlet']})")


if __name__ == "__main__":
    main()
