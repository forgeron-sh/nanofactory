#!/bin/sh
# usage: mk_run.sh <runid> <ticketnum>
set -e
d=/tmp/spike/runs/$1; rm -rf $d; mkdir -p $d/linear
git init -q --bare $d/origin.git
git clone -q ${BASE:-/tmp/spike/base} $d/repo
cd $d/repo && git remote set-url origin $d/origin.git && git push -q origin main && git branch -q -u origin/main
git config user.email spike@example.com; git config user.name spike
cp /tmp/spike/tickets/NF-$2.md $d/linear/NF-$2.md
echo "# comments of NF-$2 (append only)" > $d/linear/NF-$2.comments.md
echo $d
