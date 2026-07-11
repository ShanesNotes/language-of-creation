#!/usr/bin/env bash
# Lint worked examples for the Symbolic Lens skill (loc-lens).
set -euo pipefail

SCRIPT_PATH=${BASH_SOURCE[0]}
if [[ "$SCRIPT_PATH" == */* ]]; then
  SCRIPT_DIR=${SCRIPT_PATH%/*}
else
  SCRIPT_DIR=.
fi
EXAMPLES_DIR="$SCRIPT_DIR/examples"

required_files=(
  "david-samuel-kings.md"
  "judges-3-7.md"
)

required_h2=(
  "## Historical Arc"
  "## Symbolic Readout"
  "## Resistance log"
  "## Confidence ledger"
)

for name in "${required_files[@]}"; do
  path="$EXAMPLES_DIR/$name"
  [[ -f "$path" ]] || { echo "missing: $path" >&2; exit 1; }

  for heading in "${required_h2[@]}"; do
    grep -Fxq -- "$heading" "$path" || {
      echo "missing heading in $name: $heading" >&2
      exit 1
    }
  done

  # At least one markdown table (header row with pipes)
  if ! grep -Eq '^\|.+\|$' "$path"; then
    echo "missing markdown table in $name" >&2
    exit 1
  fi
done

echo "check_examples: OK"
exit 0
