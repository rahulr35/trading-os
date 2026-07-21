# Market Domain

The Market domain models the external financial market.

It provides structured representations of market data that can be used by reconstruction, analytics, and intelligence.

The Market domain describes reality.

It does not make trading decisions.

---

# Purpose

The Market domain answers questions such as:

* What instrument is being traded?
* Which exchange does it belong to?
* What was the market price?
* What did the market look like at a specific point in time?

The Trading domain models the trader.

The Market domain models the market.

---

# Domain Model

The Market domain consists of immutable business concepts.

```text
Exchange
      │
      ▼
MarketSymbol
      │
      ▼
Instrument
      │
      ├─────────────┐
      ▼             ▼
Quote          Candle
```

Each concept represents an observable market fact.

---

# Exchange

An Exchange represents a marketplace where financial instruments are traded.

Examples include:

* NSE_EQ
* BSE_EQ
* NSE_FNO

The Exchange identifies where an instrument is listed and traded.

---

# MarketSymbol

A MarketSymbol uniquely identifies an instrument within an exchange.

Examples:

* INFY
* RELIANCE
* TCS
* NIFTY

Market symbols are modeled explicitly as Value Objects rather than primitive strings.

---

# Instrument

An Instrument uniquely identifies a tradable asset.

An Instrument combines:

* Exchange
* MarketSymbol

The Instrument is used throughout the system to associate:

* Executions
* Trades
* Quotes
* Candles
* Market analysis

Every trading activity references an Instrument.

---

# Quote

A Quote represents the current market state for an Instrument.

Typical attributes include:

* Last traded price
* Bid
* Ask
* Volume
* Timestamp

Quotes describe a single point in time.

---

# Candle

A Candle represents market activity over a fixed time interval.

Typical attributes include:

* Open
* High
* Low
* Close
* Volume
* Timeframe

Candles are historical observations.

They never change after the interval has closed.

---

# Market Data Principles

Market data is treated as evidence.

The Market domain does not generate information.

It records observations published by exchanges or market data providers.

Derived concepts such as indicators, zones, or trends belong outside the Market domain.

---

# Relationship to Trading

The Market domain provides context.

The Trading domain provides behaviour.

For example:

```text
Market
------
Instrument
Quote
Candle

        │

        ▼

Trading
--------
TradeExecution
Trade
Position
```

Trading references market concepts.

The Market domain has no knowledge of trading behaviour.

---

# Relationship to Evidence

Market observations become Evidence.

Examples include:

* Historical candles
* Live quotes
* Exchange events

Evidence stores the observation.

The Market domain defines its structure.

---

# Future Evolution

The Market domain will expand to support additional capabilities including:

* Multi-timeframe candles
* Corporate actions
* Trading sessions
* Market holidays
* Economic events
* News integration
* Supply and Demand zones
* Technical indicators

These additions will remain deterministic representations of market information.

Interpretation of market data belongs in higher layers.

---

# Design Principles

The Market domain follows several core principles.

## Observable

Market objects represent published market information.

They never represent opinions.

---

## Immutable

Historical market data should never change.

Corrections are represented as new observations.

---

## Independent

The Market domain has no dependency on:

* Brokers
* Databases
* User interfaces
* Artificial intelligence

It models the market independently of how the data is obtained.

---

## Reusable

Market concepts are shared across multiple capabilities including:

* Trade reconstruction
* Analytics
* Supply and Demand analysis
* Pattern recognition
* AI reasoning

The Market domain provides a common language for describing financial markets.

---

# Architectural Importance

The Market domain provides the external context in which trading occurs.

Trading describes what the user did.

Market describes the environment in which those decisions were made.

Together with the Evidence and Trading domains, the Market domain forms one of the three foundational business domains of Trading OS.
