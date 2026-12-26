# Hack4Hack Analytics Challenge 2026 — Round 1 ("The Kirana10 Case")

Complete solution for Round 1 of the Kirana10 Analytics Challenge, covering both Part A (numerical answers A1–A10) and Part B (board report, 90-day action plan, interactive dashboard, and reproducible test suite).

## Project Structure

```
D:/HACK4HACK/
├── analysis/
│   ├── a1_a10/
│   │   ├── calc_a1_a3.py         # Computes A1–A3 (delivered orders, Net Revenue, CM Sep/Nov)
│   │   ├── calc_a4_a7.py         # Computes A4–A7 (cohort repeat rate, late repeat rate, store B03 late share, rider refunds)
│   │   └── calc_a8_a10.py        # Computes A8–A10 (app version conversion, FEST50 impact, CAC per channel)
├── answers/
│   ├── answers_part_a.md         # Final numerical answers table (A1–A10)
│   ├── answer_sheet_page1.md     # Official summary page 1
│   ├── board_report.md           # Comprehensive board report
│   └── board_report.tex          # LaTeX source for PDF board report
├── src/
│   ├── cleaning/
│   │   └── clean.py              # Data ingestion, QA filtering, store S000 exclusion, currency normalization (P-stores)
│   └── dashboard/
│       ├── app.py                # Streamlit interactive dashboard
│       └── startup.sh            # Launch script for Streamlit
├── tests/
│   └── test_calculations.py      # Pytest verification suite for A1–A3
└── README.md                     # Project documentation
```

## Quick Start & Verification

### 1. Run Data Cleaning & Ingestion
```bash
python src/cleaning/clean.py
```

### 2. Run Numerical Calculation Scripts
```bash
python analysis/a1_a10/calc_a1_a3.py
python analysis/a1_a10/calc_a4_a7.py
python analysis/a1_a10/calc_a8_a10.py
```

### 3. Run Test Suite
```bash
pytest tests/test_calculations.py
```

### 4. Launch Interactive Dashboard
```bash
streamlit run src/dashboard/app.py
```

---
*Hack4Hack Analytics Challenge 2026 — kirana10 Case Submission*
