#!/usr/bin/env bash
# SCOPE: structural regression check only (sections/counts/tokens present).
# It cannot and does not validate semantic content; an adversarially crafted
# file can pass. Content quality is guarded by the cold-agent protocol,
# orchestrator diff review, and the adversarial gate (see lens/reviews/).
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

# Substantive minima (adversarial gate F2)
MIN_READOUT_ROWS=5
MIN_RESISTANCE_BULLETS=3
MIN_LEDGER_ROWS=8

# Count markdown table data rows under a given H2 until the next H2.
# Skips header row and separator rows (|---|).
count_table_data_rows() {
  local file=$1
  local heading=$2
  awk -v heading="$heading" '
    $0 == heading { in_sec=1; next }
    in_sec && /^## / { exit }
    in_sec && /^\|/ {
      line=$0
      # separator: only pipes, dashes, colons, spaces
      if (line ~ /^\|[-:| ]+\|$/) next
      # first pipe-row in section is header
      if (!seen_header) { seen_header=1; next }
      n++
    }
    END { print n+0 }
  ' "$file"
}

count_resistance_bullets() {
  local file=$1
  awk '
    $0 == "## Resistance log" { in_sec=1; next }
    in_sec && /^## / { exit }
    in_sec && /^- / { n++ }
    END { print n+0 }
  ' "$file"
}

for name in "${required_files[@]}"; do
  path="$EXAMPLES_DIR/$name"
  [[ -f "$path" ]] || { echo "missing: $path" >&2; exit 1; }

  for heading in "${required_h2[@]}"; do
    grep -Fxq -- "$heading" "$path" || {
      echo "missing heading in $name: $heading" >&2
      exit 1
    }
  done

  if ! grep -Eq '^\|.+\|$' "$path"; then
    echo "missing markdown table in $name" >&2
    exit 1
  fi

  readout_rows=$(count_table_data_rows "$path" "## Symbolic Readout")
  if (( readout_rows < MIN_READOUT_ROWS )); then
    echo "$name: Symbolic Readout data rows=$readout_rows (need >=$MIN_READOUT_ROWS)" >&2
    exit 1
  fi

  resistance_bullets=$(count_resistance_bullets "$path")
  if (( resistance_bullets < MIN_RESISTANCE_BULLETS )); then
    echo "$name: Resistance log bullets=$resistance_bullets (need >=$MIN_RESISTANCE_BULLETS)" >&2
    exit 1
  fi

  ledger_rows=$(count_table_data_rows "$path" "## Confidence ledger")
  if (( ledger_rows < MIN_LEDGER_ROWS )); then
    echo "$name: Confidence ledger data rows=$ledger_rows (need >=$MIN_LEDGER_ROWS)" >&2
    exit 1
  fi
done

echo "check_examples: OK"
exit 0
