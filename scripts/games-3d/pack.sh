# pack.sh in.glb out.glb [texsize]
cd /tmp/v/gt; t=$(mktemp -d); G="node node_modules/.bin/gltf-transform"
$G resize "$1" $t/b.glb --width ${3:-1024} --height ${3:-1024} >/dev/null 2>&1
$G webp $t/b.glb $t/c.glb --quality ${4:-80} >/dev/null 2>&1; $G meshopt $t/c.glb "$2" --level high --quantize-position ${5:-12} --quantize-normal 8 --quantize-color 8 --quantize-weight 8 --quantize-texcoord 12 2>&1 | grep info; rm -rf $t
