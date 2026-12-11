#!/bin/sh
# usage: mk_run.sh <runid> <ticketnum> [design]   builds /tmp/spike/runs/<runid> from spike2/base and the ticket
set -e
S=${SPIKE:-/home/user/nanofactory/spike2}
if [ ! -d /tmp/spike/base/.git ]; then
  rm -rf /tmp/spike/base; cp -r $S/base /tmp/spike/base; cd /tmp/spike/base
  git init -q -b main; git config user.email spike@example.com; git config user.name spike
  git add -A; git commit -q -m "base"
fi
mkdir -p /tmp/spike/hidden; cp $S/hidden/*.py /tmp/spike/hidden/
d=/tmp/spike/runs/$1; rm -rf $d; mkdir -p $d/linear
git init -q --bare $d/origin.git
git clone -q /tmp/spike/base $d/repo 2>/dev/null
cd $d/repo && git remote set-url origin $d/origin.git && git push -q origin main && git branch -q -u origin/main
git config user.email spike@example.com; git config user.name spike
cp $S/tickets/NF-$2.md $d/linear/NF-$2.md
echo "# comments of NF-$2 (append only)" > $d/linear/NF-$2.comments.md
[ -n "$3" ] && cp $S/designs/$3.md $d/linear/Design-$3.md
echo $d
