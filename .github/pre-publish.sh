#!/usr/bin/env bash
# Pre-publish gate for the ACR publish workflow: pyright + unit tests over
# skills/hub-scripts, mirroring the prior publish gate so a direct push to main or a
# workflow_dispatch publish can't ship a red suite.
set -euo pipefail
python3 -m pip install -r requirements-dev.txt
pyright
python -m unittest discover -s tests -p 'test_*.py'
