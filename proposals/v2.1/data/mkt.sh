#!/bin/sh
# mkt.sh <arm> <task> <rep> -> /tmp/x/runs/A/<arm>/<task>-r<rep>
set -eu
d=/tmp/x/runs/A/$1/$2-r$3
rm -rf "$d"; mkdir -p "$d"
/tmp/v2lab/v2lab/prep.sh "$2" "$d/repo" >/dev/null
cp /tmp/v2lab/v2lab/tasks/$2/ticket.md "$d/ticket.md"
echo "$d"
