#!/usr/bin/env bash
# Nova Retail ETL runner for Linux/Mac (use with cron).
set -e

# Move to project root (folder above this script)
cd "$(dirname "$0")/.."

# Activate virtual environment (adjust if your path differs)
source venv/bin/activate

# Run pipeline as a module so 'from python.x' imports resolve
python -m python.pipeline >> "logs/pipeline_$(date +%F).log" 2>&1
