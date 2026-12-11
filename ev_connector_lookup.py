"""CLI lookup utility for global EV charging connector & CHAdeMO datasets."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent / "data"


def load_connectors() -> list[dict[str, Any]]:
    return json.loads((DATA_DIR / "connectors.json").read_text(encoding="utf-8"))


def load_chademo_vehicles() -> list[dict[str, Any]]:
    return json.loads((DATA_DIR / "chademo-vehicles.json").read_text(encoding="utf-8"))


def filter_connectors(region: str = "", current_type: str = "") -> list[dict[str, Any]]:
    rows = load_connectors()
    if region:
        needle = region.strip().lower()
        rows = [r for r in rows if any(needle in reg.lower() for reg in r["primary_regions"])]
    if current_type:
        ct = current_type.strip().upper()
        rows = [r for r in rows if ct in r["current_type"].upper()]
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="EVBBC Global EV Connector Lookup CLI")
    parser.add_argument("--region", default="", help="Filter connectors by region substring (e.g. Europe, North America)")
    parser.add_argument("--current-type", default="", help="Filter by AC or DC")
    parser.add_argument("--chademo-vehicles", action="store_true", help="List CHAdeMO-equipped reference vehicles")
    args = parser.parse_args(argv)

    if args.chademo_vehicles:
        print(json.dumps(load_chademo_vehicles(), indent=2))
        return 0

    print(json.dumps(filter_connectors(region=args.region, current_type=args.current_type), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
