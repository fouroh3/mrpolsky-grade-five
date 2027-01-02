cd /tmp/v; timeout ${T:-110} ./bl/bin/python -I "$@" 2>&1 | grep -v 'INFO\|render  \|Fra:\|^$' | tail -${L:-40}
