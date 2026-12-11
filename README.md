# Global EV Charging Connector & CHAdeMO Compatibility Dataset

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Data: JSON & CSV](https://img.shields.io/badge/Data-JSON%20%7C%20CSV-green.svg)](data/)

Machine-readable reference dataset (`JSON` + `CSV`) and zero-dependency Python CLI for comparing global EV charging connector standards (**CCS2, CCS1, CHAdeMO, NACS / SAE J3400, GB/T DC, Type 2, Type 1**) and auditing legacy CHAdeMO vehicle compatibility across regions.

Maintained by the engineering team at **[EVBBC](https://www.evbbc.com/en/)**.

## Included Datasets

- [`data/connectors.json`](data/connectors.json) — Structured electrical, regional, and protocol metadata for 7 global AC/DC charging standards.
- [`data/chademo-vehicles.json`](data/chademo-vehicles.json) — Reference list of major CHAdeMO-equipped EVs by region and model generation to help site operators plan dual-standard (CCS2 + CHAdeMO) DC charging sites or adapters.

## Quick Start

```bash
# List all connector standards for Europe
python ev_connector_lookup.py --region Europe

# Inspect CHAdeMO-compatible vehicles
python ev_connector_lookup.py --chademo-vehicles

# Filter by DC fast charging connectors only
python ev_connector_lookup.py --current-type DC

# Run dataset integrity tests
python -m unittest discover -v
```

## Full Buyer & Engineering Guides

- [CHAdeMO Vehicle Compatibility Guide (2026)](https://www.evbbc.com/en/guides/chademo-vehicle-compatibility/)
- [EV Charging Connector Comparison (Type 2, CCS, CHAdeMO, NACS, GB/T)](https://www.evbbc.com/en/guides/connector-comparison/)
- [Commercial DC Fast Chargers (Multi-Standard CCS / CHAdeMO / NACS / GB/T)](https://www.evbbc.com/en/products/dc-fast-chargers/)
- [Mobile & Portable DC EV Chargers](https://www.evbbc.com/en/products/mobile-ev-chargers/) & [20kW Portable V2V Rescue Charger](https://www.evbbc.com/en/products/models/20kw-vehicle-to-vehicle-dc-charger/)
- [Live 8-Language OCPP CSMS Demo](https://demo.evbbc.com/)

## Disclaimer

Vehicle inlet configurations can vary by model year, trim, and import market (for example, grey-import Japanese domestic EVs in Oceania, Africa, or Europe). Always verify the physical inlet on the vehicle before procuring chargers or adapters.

## License

MIT © [EVBBC (Xuchang Jiachuang New Energy Technology Co., Ltd.)](https://www.evbbc.com/en/)
