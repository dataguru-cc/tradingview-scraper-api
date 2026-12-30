# TradingView Scraper API

Scrape TradingView with a JSON API. This repo has working Python examples for DataGuru's TradingView scraper APIs: TradingView Custom Indicators, TradingView Technical & Fundamental Analysis and TradingView Trading Strategies.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0006 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## TradingView APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [TradingView Custom Indicators](#tradingview-custom-indicators) | Scrape community custom indicators from TradingView including title, author, badge, description, publish date, boosts, and preview image. | $0.0006 | [https://dataguru.cc/apis/tradingview-custom-indicators/](https://dataguru.cc/apis/tradingview-custom-indicators/) |
| [TradingView Technical & Fundamental Analysis](#tradingview-technical-fundamental-analysis) | Scrape technical indicator summaries (RSI, MACD, Moving Averages), author opinions, bull vs. bear arguments, and earnings call transcripts with executive speaker labels. | $0.0006 | [https://dataguru.cc/apis/tradingview-technical-analysis/](https://dataguru.cc/apis/tradingview-technical-analysis/) |
| [TradingView Trading Strategies](#tradingview-trading-strategies) | Scrape community trading strategies from TradingView including title, author, badge, description, publish date, boosts, and preview image. | $0.0006 | [https://dataguru.cc/apis/tradingview-trading-strategies/](https://dataguru.cc/apis/tradingview-trading-strategies/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/tradingview-scraper-api.git
cd tradingview-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py tradingview-custom-indicators
```

## Examples

Every example covers all 3 TradingView APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O tradingview.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### TradingView Custom Indicators

Scrape community custom indicators from TradingView including title, author, badge, description, publish date, boosts, and preview image.

- Endpoint: `POST https://api.dataguru.cc/api/v1/tradingview/indicators`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/tradingview-custom-indicators/
- Documentation: https://dataguru.cc/documentation/tradingview-custom-indicators/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `url` | string | no | TradingView indicators directory or specific indicator URL Default: `https://www.tradingview.com/scripts/indicators/`. |

**Response fields:** `title`, `author`, `badge`, `summary`, `url`, `publication_date`, `boosts`, `comments_count`, `preview_image`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tradingview/indicators" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "custom_indicators": [
    {
      "title": "Ehlers Fractal Integrity Trail [SchizoQuant]",
      "author": "SchizoQuant",
      "badge": "Indicator",
      "summary": "🟣Ehlers Fractal Integrity Trail is an adaptive trend-following indicator built around John Ehlers' Fractal Adaptive Moving Average (FRAMA), tracking-error-based defensive boundaries, and structural reversal confirmation. Rather than relying on conventional moving-average crossovers, the indicator evaluates price roughness to adjust filtering sensitivity. It combines fractal dimension analysis…",
      "url": "https://www.tradingview.com/script/BssuTLg0-Ehlers-Fractal-Integrity-Trail-SchizoQuant/",
      "publication_date": "2026-12-14T08:50:42.000Z",
      "boosts": 140,
      "comments_count": 4,
      "preview_image": "https://s3.tradingview.com/b/BssuTLg0_mid.png?v=1797249084"
    },
    {
      "title": "Apex Sniper PRO V3",
      "author": "Aashu_Analytics",
      "badge": "Indicator",
      "summary": "# 🚀 Apex Sniper PRO V3 | Smart Money Concepts (SMC), Liquidity Sweeps, BOS & Auto Entry/SL/TP **Apex Sniper PRO V3** is a Pine Script v6 trading indicator designed to help traders identify potential market reversals and continuation opportunities using Smart Money Concepts (SMC) and liquidity-based market structure. Instead of filling your chart with unnecessary drawings and multiple indicators…",
      "url": "https://www.tradingview.com/script/2zCuJSdl-Apex-Sniper-PRO-V3/",
      "publication_date": "2026-12-13T17:40:45.000Z",
      "boosts": 26,
      "comments_count": 0,
      "preview_image": "https://s3.tradingview.com/2/2zCuJSdl_mid.png?v=1797244509"
    },
    {
      "title": "Value Zone Trend [QuantAlgo]",
      "author": "QuantAlgo",
      "badge": "Indicator",
      "summary": "🟢 Overview The Value Zone Trend is a trend-following indicator that reads the trend from initiative volume: the volume that carries price out of the zone where the market has recently accepted value. It helps traders follow trends backed by buyers or sellers acting beyond value, and spot when price has returned to balance, across every timeframe and market. 🟢 How It Works The indicator is built…",
      "url": "https://www.tradingview.com/script/2fWLVhrL-Value-Zone-Trend-QuantAlgo/",
      "publication_date": "2026-12-11T13:19:56.000Z",
      "boosts": 464,
      "comments_count": 1,
      "preview_image": "https://s3.tradingview.com/2/2fWLVhrL_mid.png?v=1797000996"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TradingView Custom Indicators",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### TradingView Technical & Fundamental Analysis

Scrape technical indicator summaries (RSI, MACD, Moving Averages), author opinions, bull vs. bear arguments, and earnings call transcripts with executive speaker labels.

- Endpoint: `POST https://api.dataguru.cc/api/v1/tradingview/analysis`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/tradingview-technical-analysis/
- Documentation: https://dataguru.cc/documentation/tradingview-technical-analysis/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or TradingView/analysis URL (e.g. NASDAQ-AAPL) |

**Response fields:** `technical_indicator_summaries`, `author_opinions`, `bull_vs_bear_arguments`, `earnings_call_transcripts`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tradingview/analysis" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "NASDAQ-AAPL"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "technical_and_fundamental_analysis": {
    "technical_indicator_summaries": {
      "rsi": "Neutral",
      "macd": "Buy",
      "moving_averages": "Buy"
    },
    "author_opinions": [
      {
        "author": "AnabelSignals",
        "stance": "Bullish",
        "summary": "My dear subscribers, My technical analysis for APPLE is below: The price is coiling around a solid key level - 338.45 Bias - Bullish Technical Indicators: Pivot Points High anticipates a potential price reversal. Super trend shows a clear buy, giving a perfect indicators' convergence. Goal - 3"
      },
      {
        "author": "Sarav_",
        "stance": "Bearish",
        "summary": "AAPL is approaching a critical decision zone within its broader ascending channel. While the primary trend remains bullish, the internal daily structure and weakening RSI suggest increasing downside pressure. 🔶 FIBONACCI & MARKET STRUCTURE Measuring the November bullish impulse from $325.06 to $36"
      }
    ],
    "bull_vs_bear_arguments": {
      "bull": [],
      "bear": []
    },
    "earnings_call_transcripts": []
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TradingView Technical & Fundamental Analysis",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### TradingView Trading Strategies

Scrape community trading strategies from TradingView including title, author, badge, description, publish date, boosts, and preview image.

- Endpoint: `POST https://api.dataguru.cc/api/v1/tradingview/strategies`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/tradingview-trading-strategies/
- Documentation: https://dataguru.cc/documentation/tradingview-trading-strategies/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `url` | string | no | TradingView strategies directory or specific strategy URL Default: `https://www.tradingview.com/scripts/strategies/`. |

**Response fields:** `title`, `author`, `badge`, `summary`, `url`, `publication_date`, `boosts`, `comments_count`, `preview_image`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tradingview/strategies" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "trading_strategies": [
    {
      "title": "FVGStructure",
      "author": "PyneSys",
      "badge": "Library",
      "summary": "FVGStructure This library holds the building blocks of fair value gap entry models: the three-candle gap, swing points, breaks of structure and changes of character, the order block before a move, and the extreme of a range of bars. We wrote it for our research scripts, and you can import it into yours. How it works 1. Gaps. Three candles leave a fair value gap when the wicks of the first and the…",
      "url": "https://www.tradingview.com/script/NTy4fO0s-FVGStructure/",
      "publication_date": "2026-12-05T12:14:58.000Z",
      "boosts": 3,
      "comments_count": 0,
      "preview_image": "https://s3.tradingview.com/n/NTy4fO0s_mid.png?v=1796482235"
    },
    {
      "title": "VirtualPortfolio",
      "author": "fly_coolbot",
      "badge": "Library",
      "summary": "VirtualPortfolio lets a Pine script hold and trade several symbols at once : a stock/bond/gold mix, a sector rotation, or a risk-parity portfolio. TradingView's built-in strategy engine trades only the chart's symbol, so multi-asset ideas usually cannot be backtested properly. This library keeps a virtual portfolio for you, with cash, positions, commissions, and the performance statistics you'd…",
      "url": "https://www.tradingview.com/script/uhEQqq3i/",
      "publication_date": "2026-11-30T04:01:43.000Z",
      "boosts": 0,
      "comments_count": 0,
      "preview_image": "https://s3.tradingview.com/u/uhEQqq3i_mid.png?v=1796040241"
    },
    {
      "title": "YearlyPerformanceTable",
      "author": "Ku_Hero",
      "badge": "Library",
      "summary": "Yearly Performance Table (library) This library is for strategy authors. It reads the closed trades of your strategy and draws a table with one row per calendar year: Year | Net profit | Max drawdown | Trades | Profit factor | Win rate plus an \"All\" row for the whole history, labelled with the first and last year that has closed trades, e.g. \"All (2012-2026)\". An optional second table shows net…",
      "url": "https://www.tradingview.com/script/gRtG6oS4-YearlyPerformanceTable/",
      "publication_date": "2026-11-13T10:11:28.000Z",
      "boosts": 2,
      "comments_count": 0,
      "preview_image": "https://s3.tradingview.com/g/gRtG6oS4_mid.png?v=1794567116"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TradingView Trading Strategies",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
