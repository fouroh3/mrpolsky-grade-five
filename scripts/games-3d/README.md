# How the realistic 3D art is made

The games load finished models from `site/assets/games/3d/`. These scripts make those models. They need Blender as a Python module (`pip install bpy`), the MPFB add-on with the free (CC0) MakeHuman packs, and CC0 models and textures from Poly Haven (`ph.py` downloads them).

- `kit.py`: shared tools for building rooms and props, and for baking light into them.
- `ppl.py`, `hair.py`, `person.py`, `cast.py`, `mkcast.py`: the people. `cast.py` lists everyone. Faces are invented; nobody is meant to be a real person. Only heads and hands are kept under the clothes.
- `room1.py`, `room2.py`, `room3.py`, `things.py`: the Confederation Table room and the things on its table.
- `pack.sh`: shrinks a model for the web with gltf-transform.

In the browser, `site/assets/games/3d/real3d.js` loads the models and handles faces, poses, hair, cloth and baked light.
