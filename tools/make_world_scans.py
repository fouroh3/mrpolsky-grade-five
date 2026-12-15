"""Turn open-licensed 3D scans (STL) into small files for the Crossroads world.

Usage: python3 tools/make_world_scans.py <folder of .stl files>
Each scan is simplified to about 30,000 triangles, stood upright, scaled to height 1 and written as
site/worlds/ancient-world/scans/<id>.bin: 'CRS1', vertex count, triangle count (uint32 each),
then int16 x,y,z per vertex (value / 32767 = position, y from 0 to 1) and uint16 or uint32 indices.
Needs: pip install trimesh fast-simplification numpy
"""
import sys, os, struct
import numpy as np, trimesh, fast_simplification

OUT = os.path.join(os.path.dirname(__file__), '..', 'site', 'worlds', 'ancient-world', 'scans')
# id: (file name, target triangles, up axis as a rotation matrix name, turn in degrees so the front faces +z)
SCANS = {
    'thutmose': ('thutmose.stl', 34000, 'z', 0),
    'caracalla': ('caracalla.stl', 34000, 'z', 0),
    'krater': ('krater.stl', 16000, 'z', 0),
    'lion': ('lion.stl', 26000, 'z', 0),
}

def convert(sid, path, target, up, turn):
    m = trimesh.load(path, force='mesh'); m.merge_vertices()
    v, f = np.asarray(m.vertices, dtype=np.float32), np.asarray(m.faces, dtype=np.uint32)
    if len(f) > target:
        v, f = fast_simplification.simplify(v, f, target_count=target)
    v = np.asarray(v, dtype=np.float64)
    if up == 'z': v = v[:, [0, 2, 1]] * [1, 1, -1]
    elif up == '-y': v = v * [1, -1, -1]
    a = np.radians(turn); c, s = np.cos(a), np.sin(a)
    v = v @ np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]])
    lo, hi = v.min(0), v.max(0); h = hi[1] - lo[1]
    v = (v - [(lo[0] + hi[0]) / 2, lo[1], (lo[2] + hi[2]) / 2]) / h
    q = np.clip(np.round(v * 32767 / max(1.0, np.abs(v).max())), -32767, 32767).astype('<i2')
    scale = max(1.0, np.abs(v).max())
    idx = f.astype('<u2' if len(v) < 65536 else '<u4')
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, sid + '.bin'), 'wb') as o:
        o.write(b'CRS1' + struct.pack('<IIf', len(v), len(f), scale)); o.write(q.tobytes()); o.write(idx.tobytes())
    print(sid, len(v), 'vertices', len(f), 'triangles', os.path.getsize(os.path.join(OUT, sid + '.bin')) // 1024, 'KB', 'size', np.round(hi - lo, 1))

if __name__ == '__main__':
    src = sys.argv[1]
    for sid, (name, target, up, turn) in SCANS.items():
        p = os.path.join(src, name)
        if os.path.exists(p) and (len(sys.argv) < 3 or sid in sys.argv[2:]): convert(sid, p, target, up, turn)
