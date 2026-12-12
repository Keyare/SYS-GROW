"""Validate the R001 source-labelled snapshot; no network calls."""
import csv
from pathlib import Path
from decimal import Decimal

def load_rows(path):
    with Path(path).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    seen = set()
    for row in rows:
        key = (row["network"], row["metric"])
        if key in seen:
            raise ValueError(f"Duplicate: {key}")
        seen.add(key)
        if row["evidence"] not in {"cached_third_party","documented","primary_api","missing"}:
            raise ValueError("Unknown evidence class")
        if (row["value"] == "") != (row["evidence"] == "missing"):
            raise ValueError("Missingness mismatch")
        if not all(row[k] for k in ("network","metric","unit","source","notes")):
            raise ValueError("Incomplete provenance")
    return rows

def ratios(rows):
    values = {(r["network"],r["metric"]):r["value"] for r in rows}
    def get(metric):
        return Decimal(values[("UTXO",metric)])
    return {"enabled_node_pct":get("enabled_masternodes")/get("total_masternodes")*100,
            "single_tx_sample_pct":get("single_transaction_blocks_in_sample")/get("sample_blocks")*100}

if __name__ == "__main__":
    rows=load_rows("research/data/R001-baseline-2026-12-11.csv")
    print(f"{len(rows)} rows; {sum(r['evidence']=='missing' for r in rows)} missing")
    for name,value in ratios(rows).items():
        print(f"{name}: {value:.2f}")
