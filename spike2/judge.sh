#!/bin/sh
# usage: judge.sh <repo> <n>   runs hidden tests h<n> against the repo at its current branch head; prints OK/FAIL line + counts
repo=$1; n=$2
cp /tmp/spike/hidden/h$n.py $repo/_hidden_h$n.py
out=$(cd $repo && python3 -m unittest _hidden_h$n 2>&1 | tail -4 | tr '\n' ' ')
rm -f $repo/_hidden_h$n.py
echo "h$n: $out"
