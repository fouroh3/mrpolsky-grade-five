"""Merge the civilization files into the Ancient Civilizations hub. Run: python3 tools/add_ancient_files.py"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from ancient_files import FILES
F = pathlib.Path(__file__).resolve().parent.parent / 'content/units/ancient-civilizations.json'
d = json.loads(F.read_text()); d['files'] = FILES
F.write_text(json.dumps(d, indent=1, ensure_ascii=False)); print(len(FILES), 'files')
