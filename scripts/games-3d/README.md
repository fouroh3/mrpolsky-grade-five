# How the realistic 3D art is made

The games load finished models from `site/assets/games/3d/`. These scripts make those models. They need Blender as a Python module (`pip install bpy`), the MPFB add-on with the free (CC0) MakeHuman packs, and CC0 models and textures from Poly Haven (`ph.py` downloads them).

- `kit.py`: shared tools for building rooms and props, and for baking light into them.
- `ppl.py`, `hair.py`, `person.py`, `cast.py`, `mkcast.py`: the people. `cast.py` lists everyone. Faces are invented; nobody is meant to be a real person. Only heads and hands are kept under the clothes.
- `room1.py`, `room2.py`, `room3.py`, `things.py`: the Confederation Table room and the things on its table.
- `pack.sh`: shrinks a model for the web with gltf-transform.

In the browser, `site/assets/games/3d/real3d.js` loads the models and handles faces, poses, hair, cloth and baked light.

## Rooms, people and things for the other games

- `forge.py`, `press.py`, `party.py` build and light one room each. `deploy.sh <name>` packs the result into `site/assets/games/3d/<name>/`.
- `pitems.py` (food, games and crafts), `hammer.py`, `kids.py` (ten children) and `folk1.py` (adults). Run people with `mkf.py -- <module> all`.
- `poster.cjs` takes the picture shown while a game loads.
- `news.py` and `photo.py` make the Stop the Press news photos. The pumpkin, balloon, robot and slide are rendered. The animals are public domain (CC0) photos from iNaturalist: goat (observation 139639059), moose (111702493), owl (38276932) and dog (191739611). The library behind the owl and the bone beside the dog are rendered and added.
- Textures, models and skies are CC0 from Poly Haven. People are made with MakeHuman/MPFB (CC0 assets). Nobody is meant to be a real person.

## Outdoor games

- `site/assets/games/3d/outdoor.js` builds land, forests, grass and skies in the browser from scanned ground (`ground.py`), tree cards (`trees.py`) and skies (`sky.py`).
- `fleet.py`, `harbour.py`, `river.py`, `coast.py`, `bridge.py`, `marsh.py`, `silk.py`, `dig.py`, `robot.py`, `town.py`, `squirrel.py`: the things in each world. `digfix.py` runs after `dig.py` and before `deploy.sh dig`.
- `crew.py` (paddlers), `trade.py` (Silk Road traders), `digger.py` (field scientists) and `hike.py`: the people in those games.
- `conv_<game>.py` made the first version of each new game page. Party Planner and Sky Fleet were edited by hand afterwards, so edit those pages, not the scripts.
- `mkprev2.py` makes the preview copy, which stores the models as text because the preview host does not serve `.glb` files.
