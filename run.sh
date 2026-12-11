#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"

PYTHON=python3

if [ -x ".venv/bin/python" ]; then
    PYTHON=".venv/bin/python"
fi

"$PYTHON" -X utf8 src/run_workflow.py
