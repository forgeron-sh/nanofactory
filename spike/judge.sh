#!/bin/sh
# usage: judge.sh <repo> <n>   runs hidden tests h<n> against repo
repo=$1; n=$2
cp /tmp/spike/hidden/h$n.py $repo/_hidden_h$n.py
(cd $repo && python3 -m unittest _hidden_h$n 2>&1 | tail -15); rc=$?
rm -f $repo/_hidden_h$n.py
