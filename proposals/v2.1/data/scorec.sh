#!/bin/sh
# scorec.sh <arm> : score all runs of arm, one at a time
for d in /tmp/x/runs/A/$1/*/; do n=$(basename $d); t=${n%-r*}; r=${n##*-r}
 out=$(/tmp/v2lab/v2lab/score.sh $t $d/repo 2>/dev/null)
 echo "$1,$t,$r,$out"
done
