cd /tmp/v; for k in chair vc rest pano shell; do T=1500 L=6 bash run.sh room3.py -- ${1:-32} $k > b-$k.log 2>&1; done; echo ALL > b-done
