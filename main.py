"""Kirana10 Analytics API — FastAPI backend for Render deployment."""
import json
import os
import traceback
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

ROOT = Path(__file__).resolve().parent
API_DIR = ROOT / "data" / "api"

app = FastAPI(title="Kirana10 Analytics API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"status": "ok", "project": "Kirana10 Analytics Challenge 2026 Round 1"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/debug")
def debug():
    info = {
        "cwd": str(Path.cwd()),
        "root": str(ROOT),
        "api_dir": str(API_DIR),
        "api_dir_exists": API_DIR.exists(),
        "root_files": [p.name for p in ROOT.iterdir()] if ROOT.exists() else None,
        "api_files": [p.name for p in API_DIR.iterdir()] if API_DIR.exists() else None,
    }
    return info


def _load(name):
    p = API_DIR / name
    try:
        if not p.exists():
            return {"error": "file not found", "path": str(p), "root": str(ROOT)}
        with open(p) as f:
            return json.load(f)
    except Exception as e:
        return {"error": str(e), "traceback": traceback.format_exc(), "path": str(p)}


@app.get("/api/answers")
def answers():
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


@app.get("/api/gmv")
def gmv():
    return _load("gmv.json")


@app.get("/api/stores")
def stores():
    return _load("stores.json")


@app.get("/api/marketing")
def marketing():
    return _load("marketing.json")


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
