#!/usr/bin/env bash
# Scaffold for `claude plugin eval --scaffold` (pattern from trailofbits/skills code-improver evals).
# Copies the sample exports without margins.csv into the temporary workspace.
# Not verified: that the harness runs this script with its own location reachable via $0.
set -euo pipefail
src="$(cd "$(dirname "$0")/../../../input" && pwd)"
mkdir -p input
cp "$src"/* input/
rm -f input/margins.csv
