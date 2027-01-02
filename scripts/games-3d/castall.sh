cd /tmp/v; for g in $(echo cw,ce,ns,nb,pe,nl,rr es,ca,bc,vo,em,tf,is me,of,sj,cs,in,hu,nw ca1948,ca1993); do T=400 L=30 bash run.sh mkcast.py -- $g | grep "OK\|Err"; done
mkdir -p rt/people; for f in rt/cast/*.glb; do bash pack.sh /tmp/v/$f /tmp/v/rt/people/$(basename $f); done; echo CASTDONE
