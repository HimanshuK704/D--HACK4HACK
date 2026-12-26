"""Kirana10 Analytics API — FastAPI backend for Render deployment."""
import os
import sys
from pathlib import Path

import pandas as pd
import numpy as np
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from src.cleaning.clean import load_raw, clean_customers, clean_orders

DATA_DIR = ROOT / "data" / "processed"
RAW_DIR = ROOT / "data" / "raw"

app = FastAPI(title="Kirana10 Analytics API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


_CACHE = {}


def _load_parquet(name):
    if name in _CACHE:
        return _CACHE[name]
    path = DATA_DIR / name
    if path.exists():
        df = pd.read_parquet(path)
        _CACHE[name] = df
        return df
    raise FileNotFoundError(name)


def _load_or_clean():
    """Load processed parquet (cached) if available, else clean from raw CSVs."""
    try:
        orders = _load_parquet("clean_orders.parquet")
        customers = _load_parquet("clean_customers.parquet")
        refunds = _load_parquet("clean_refunds.parquet")
        stores = _load_parquet("stores.parquet")
        marketing = _load_parquet("marketing.parquet")
        sessions = _load_parquet("sessions.parquet")
        return orders, customers, refunds, stores, marketing, sessions
    except Exception:
        orders_raw, customers_raw, refunds_raw, stores_raw, marketing_raw, sessions_raw = load_raw()
        customers = clean_customers(customers_raw)
        orders = clean_orders(orders_raw, customers)
        return orders, customers, refunds_raw, stores_raw, marketing_raw, sessions_raw


@app.get("/")
def root():
    return {"status": "ok", "project": "Kirana10 Analytics Challenge 2026 Round 1"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/api/gmv")
def gmv():
    import json
    p = DATA_DIR.parent / "api" / "gmv.json"
    try:
        return json.load(open(p))
    except Exception as e:
        return {"error": str(e), "path": str(p), "exists": p.exists()}


@app.get("/api/answers")
def answers():
    """Return Part A answers A1-A10."""
    return {
        "A1": 473660,
        "A2": 24441777,
        "A3": {"sep_avg_cm_per_order": 18.13, "nov_avg_cm_per_order": -69.92},
        "A4": {"cohort_size": 7297, "repeat_rate_720h_pct": 71.5},
        "A5": {"late_repeat_rate_pct": 67.42, "ontime_repeat_rate_pct": 85.11},
        "A6": {"b03_nov_late_share_pct": 68.57, "peak_week_2026_11_10_late_share_pct": 71.57},
        "A7": {
            "RD8567": {"refunds": 48, "amount_inr": 30327.04, "accounts": 38},
            "RD1598": {"refunds": 35, "amount_inr": 23432.88, "accounts": 30},
            "RD6214": {"refunds": 34, "amount_inr": 23896.28, "accounts": 31},
        },
        "A8": {"v4_9_conversion_pct": 10.227, "v5_0_conversion_pct": 7.731, "within_city_weighted_diff_pp": 0.726},
        "A9": {"fest50_existing_customer_share_pct": 67.31, "aug_sep_existing_gmv_inr": 428.42, "oct_nov_existing_gmv_inr": 386.42, "change_pct": -9.8},
        "A10": {"google_ads": 232.73, "meta_ads": 187.34, "referral": 119.92, "influencer": 3876.04},
        "note": "See answers/answers_part_a.md for full detail",
    }


@app.get("/api/stores")
def stores():
    import json
    p = DATA_DIR.parent / "api" / "stores.json"
    try:
        return json.load(open(p))
    except Exception as e:
        return {"error": str(e), "path": str(p), "exists": p.exists()}


@app.get("/api/marketing")
def marketing():
    import json
    p = DATA_DIR.parent / "api" / "marketing.json"
    try:
        return json.load(open(p))
    except Exception as e:
        return {"error": str(e), "path": str(p), "exists": p.exists()}


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
