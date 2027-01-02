# ck.sh game hook "js1" "js2" ... -> m.jpg with the pictures
cd /tmp/v; g=$1; export HOOK=$2; shift 2; a=(); f=(); i=0; for j in "$@"; do i=$((i+1)); a+=("c$i-$g.jpg" "$j"); f+=("c$i-$g.jpg"); done
timeout 170 node play.cjs game-$g/index.html "${a[@]}" 2>&1 | grep -v "Warn\|UV set\|404\|^0$\|Permissions" | head -${LINES_:-14}; python3 mm.py ${W:-1280} ${H:-720} ${C:-1} "${f[@]}"
