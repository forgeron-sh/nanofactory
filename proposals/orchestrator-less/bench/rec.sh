#!/bin/sh
# rec.sh <nf> <job> <tokens> <tool_uses> <duration_ms>
echo "{\"tokens\": $3, \"tool_uses\": $4, \"duration_ms\": $5}" > $1/jobs/$2.usage.json
