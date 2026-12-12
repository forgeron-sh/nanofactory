#!/bin/sh
# mk.sh <arm> <case> <rep>  -> /tmp/x/runs/<arm>/<case>-r<rep>
set -eu
d=/tmp/x/runs/$1/$2-r$3
rm -rf "$d"; mkdir -p "$(dirname "$d")"
/tmp/v2lab/v2lab/prep-review.sh "$2" "$d" >/dev/null
git -C "$d/repo" rev-parse nf-x > "$d/.base_sha"
echo "$d"
