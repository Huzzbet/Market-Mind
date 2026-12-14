# Market Mind Lite — launch scope

## Product promise

A swipeable, short-form market intelligence feed that helps users understand what is happening across markets, the economy, companies and investment themes — and why it matters.

Keep the existing dark, mobile-first Bloomberg-meets-TikTok interface. Lite is a focused release of the existing product, not a redesign.

## Feed channels

- **For You:** the curated mix, ordered by relevance and freshness.
- **World Markets:** major indices, cross-asset moves, currencies, commodities and global developments.
- **Economic Intelligence:** central banks, inflation, employment, growth, bond yields and policy.
- **Stock Spotlight:** company-specific announcements, earnings, broker commentary and material developments.
- **Emerging Trends:** sector rotation and structural themes such as AI, cybersecurity, energy and commodities.
- **Opportunities:** reserved for research candidates that have passed primary-source catalyst confirmation or the Pro engine's technical validation. A third-party headline alone does not qualify.
- **Risk Radar:** adverse catalysts, volatility, deteriorating conditions and key thesis risks.

A card may appear in more than one channel. Empty channels should say that no matching current stories are available rather than filling space with unrelated content.

## Standard story card

Every substantive card should answer:

1. What happened? A concise, source-attributed summary.
2. Why does it matter? The economic, market or company transmission mechanism.
3. Who is affected? Relevant markets, sectors and companies.
4. What could emerge? A research angle, not an automatic buy/sell instruction.
5. What should be watched next? A measurable follow-up, event, trigger or risk.
6. Evidence: source name, original URL, publication time and data-as-at time where relevant.

Separate reported facts, market observations and Market Mind interpretation. Label delayed, stale, partial or unconfirmed data explicitly.

## Lite release includes

- Existing swipe-card design and navigation.
- Horizontal channel filters within the Feed.
- Existing Pulse, ASX, US, Markets and Watchlist sections.
- Source links and save/detail actions already present in the app.
- Freshness and payload-shape checks before static editorial cards are displayed.
- A confirmed scanner status only when the scanner timestamp is valid and recent.

## Keep out of Lite for now

- Complex backtesting and strategy optimisation interfaces.
- Full valuation modelling as a core feed requirement.
- Personalised portfolio advice or automated trade execution.
- Claims of institutional flow, broker consensus or live data unless a reliable, authorised source is connected and verified.

## Pro engine — parallel development

Continue the deeper research engine separately from the Lite interface:

- 200-session OHLCV history and robust technical validation.
- Six setup-family recognition and explainable scoring.
- Catalyst verification and company/sector mapping.
- Sector rotation and market-regime analysis.
- Watchlist lifecycle and thesis-change tracking.
- 5/10/20-session performance, MFE/MAE and score calibration.

The engine must not publish a numeric score or precise trigger when required inputs are missing. Scores are research priority, not probabilities or expected returns.

## Release gates

Before calling Lite beta-ready:

- Confirm feed freshness and source timestamps.
- Test all channel filters with populated and empty categories.
- Verify source links and save/detail interactions.
- Test mobile and desktop layouts.
- Confirm the deployed app's data endpoints and data-provider permissions.
- Complete an Australian regulatory review of the intended product presentation and distribution model.
