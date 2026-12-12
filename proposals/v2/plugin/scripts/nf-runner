#!/bin/sh
# Runner for nf-dispatch: runs one job as a headless Claude Code session and writes what the dispatcher reads.
#   usage: nf-run-claude.sh <nf>/jobs/<job>.json
# NOT RUN in the spike (claude -p is not signed in in the spike container): the flags are those of
# https://code.claude.com/docs/en/headless (official); check them against your version before use.
set -eu
job="$1"; dir="$(dirname "$job")"; id="$(basename "$job" .json)"
workdir="$(jq -r .workdir "$job")"; model="$(jq -r .model "$job")"; budget="$(jq -r .budget_min "$job")"
cd "$workdir"
# --bare: no auto-discovery of hooks, skills, CLAUDE.md (the prompt carries the method). --max-turns and
# --max-budget-usd cap a runaway session; the dispatcher also times the job out (timeouts()).
jq -r .prompt "$job" | timeout "$((budget * 120))" claude -p --bare --model "$model" \
  --max-turns 60 --max-budget-usd "${NF_MAX_USD:-3}" --permission-mode acceptEdits \
  --allowedTools "Bash,Read,Edit,Write,Glob,Grep" --output-format json > "$dir/$id.raw.json" || true
jq -r '.result // ""' "$dir/$id.raw.json" > "$dir/$id.out.tmp"
jq '{tokens: ((.usage.input_tokens // 0) + (.usage.output_tokens // 0) + (.usage.cache_read_input_tokens // 0) + (.usage.cache_creation_input_tokens // 0)), cost_usd: .total_cost_usd, tool_uses: .num_turns, duration_ms: .duration_ms}' \
  "$dir/$id.raw.json" > "$dir/$id.usage.json" || echo '{}' > "$dir/$id.usage.json"
mv "$dir/$id.out.tmp" "$dir/$id.out"          # last: the dispatcher reads .out as "the job ended"
