#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"

PYTHON=python

if [ -x ".venv/bin/python" ]; then
    PYTHON=".venv/bin/python"
fi

echo "Verifying raw data..."
"$PYTHON" -X utf8 src/verify_checksums.py

echo "Running Tmax analysis..."
"$PYTHON" -X utf8 src/analysis_tmax.py

echo "Reproduction completed successfully."
