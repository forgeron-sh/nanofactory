#!/bin/sh
# usage: mkrun.sh <run-id>   -> /tmp/orch/runs/<id>/{origin.git,nf,seed}
set -e
R=/tmp/orch/runs/$1; rm -rf $R; mkdir -p $R; cd $R
git init -q --bare -b main origin.git
cp -r /tmp/orch/src/base seed; cd seed
git init -q -b main; git config user.email s@x; git config user.name s
git add -A; git commit -q -m base; git push -q $R/origin.git main
python3 /tmp/orch/prop/bin/nf-dispatch init --nf $R/nf --origin $R/origin.git --id P-SHOP-1 --title "Checkout summary" >/dev/null
cp /tmp/orch/tickets/NF-1[1-4].md $R/nf/tickets/
echo $R
