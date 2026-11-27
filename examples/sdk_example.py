"""TradingView scraper API: DataGuru Python SDK example.

Runs DataGuru's TradingView APIs and prints the JSON they return:
  - TradingView Custom Indicators: $0.0012 per successful request ($1.20 per 1,000)
  - TradingView Technical & Fundamental Analysis: $0.0022 per successful request ($2.20 per 1,000)
  - TradingView Trading Strategies: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py tradingview-custom-indicators
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def tradingview_custom_indicators(dg):
    """TradingView Custom Indicators: Scrape community custom indicators from TradingView including title, author, badge, description, publish date, boosts, and preview image."""
    return dg.call("tradingview-custom-indicators")


def tradingview_technical_analysis(dg):
    """TradingView Technical & Fundamental Analysis: Scrape technical indicator summaries (RSI, MACD, Moving Averages), author opinions, bull vs. bear arguments, and earnings call transcripts with executive speaker labels."""
    return dg.call(
        "tradingview-technical-analysis",
        target="NASDAQ-AAPL",
    )


def tradingview_trading_strategies(dg):
    """TradingView Trading Strategies: Scrape community trading strategies from TradingView including title, author, badge, description, publish date, boosts, and preview image."""
    return dg.call("tradingview-trading-strategies")


EXAMPLES = {
    "tradingview-custom-indicators": tradingview_custom_indicators,
    "tradingview-technical-analysis": tradingview_technical_analysis,
    "tradingview-trading-strategies": tradingview_trading_strategies,
}
DEFAULT = ['tradingview-custom-indicators', 'tradingview-technical-analysis', 'tradingview-trading-strategies']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
