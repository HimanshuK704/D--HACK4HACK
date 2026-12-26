#!/bin/bash
# Kirana10 Dashboard Startup Script
cd "$(dirname "$0")"
streamlit run app.py --server.port 8501 --server.enableCORS false