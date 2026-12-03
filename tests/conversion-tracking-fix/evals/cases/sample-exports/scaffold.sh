#!/usr/bin/env bash
# Scaffold for `claude plugin eval --scaffold` (pattern from trailofbits/skills code-improver evals).
# Copies the sample exports into the temporary workspace, so the agent never gets a path into this
# repository, where expected.md and the graders sit next to the inputs.
# Not verified: that the harness runs this script with its own location reachable via $0.
set -euo pipefail
src="$(cd "$(dirname "$0")/../../../input" && pwd)"
mkdir -p input
cp "$src"/* input/
