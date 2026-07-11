#!/usr/bin/env bash
# SCOPE: structural regression check only (sections/counts/tokens present).
# It cannot and does not validate semantic content; an adversarially crafted
# file can pass. Content quality is guarded by the cold-agent protocol,
# orchestrator diff review, and the adversarial gate (see lens/reviews/).

set -euo pipefail

SCRIPT_PATH=${BASH_SOURCE[0]}
if [[ "$SCRIPT_PATH" == */* ]]; then
  SCRIPT_DIR=${SCRIPT_PATH%/*}
else
  SCRIPT_DIR=.
fi
LENS_FILE="$SCRIPT_DIR/LENS.md"

required_headings=(
  "## Purpose"
  "## Primitives"
  "## Operators"
  "## Discriminators"
  "## Theorems"
  "## Reading protocol"
  "## Output format"
  "## Guardrails"
  "## Provenance"
)

[[ -f "$LENS_FILE" ]] || exit 1

for heading in "${required_headings[@]}"; do
  grep -Fxq -- "$heading" "$LENS_FILE" || exit 1
done

theorem_subheadings=0
in_theorems=0
while IFS= read -r line; do
  if [[ "$line" == "## Theorems" ]]; then
    in_theorems=1
    continue
  fi

  if (( in_theorems )) && [[ "$line" == '## '* ]]; then
    break
  fi

  if (( in_theorems )) && [[ "$line" == '### '* ]]; then
    (( theorem_subheadings += 1 ))
  fi
done < "$LENS_FILE"
(( theorem_subheadings >= 7 )) || exit 1

witness_chain_count=$(grep -Fc -- "Witness chain" "$LENS_FILE" || true)
(( witness_chain_count >= 7 )) || exit 1

required_evidence_tags=("[book]" "[OSB]" "[patristic]" "[oral]" "[synthesis]")
for tag in "${required_evidence_tags[@]}"; do
  grep -Fq -- "$tag" "$LENS_FILE" || exit 1
done

if grep -Fq -- "[[" "$LENS_FILE"; then
  exit 1
fi

line_count=$(wc -l < "$LENS_FILE")
last_line=
while IFS= read -r last_line; do
  :
done < "$LENS_FILE"
[[ -n "$last_line" ]] && (( line_count += 1 ))
(( line_count >= 200 && line_count <= 600 )) || exit 1

in_protocol=0
found_resistance=0
found_confidence=0
found_protocol_steps=(0 0 0 0 0 0 0 0 0)

while IFS= read -r line; do
  if [[ "$line" == "## Reading protocol" ]]; then
    in_protocol=1
    continue
  fi

  if (( in_protocol )) && [[ "$line" == '## '* ]]; then
    break
  fi

  if (( in_protocol )); then
    grep -Eqi '(^|[^[:alnum:]_])resistance([^[:alnum:]_]|$)' <<< "$line" && found_resistance=1
    grep -Eqi '(^|[^[:alnum:]_])confidence([^[:alnum:]_]|$)' <<< "$line" && found_confidence=1
    for (( step = 1; step <= 8; step += 1 )); do
      grep -Eq "^${step}\." <<< "$line" && found_protocol_steps[$step]=1
    done
  fi
done < "$LENS_FILE"

(( found_resistance && found_confidence )) || exit 1
for (( step = 1; step <= 8; step += 1 )); do
  (( found_protocol_steps[$step] )) || exit 1
done
