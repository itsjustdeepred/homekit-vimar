"""Stampa la versione di Home Assistant (es. 2026.12.3) definita in homeassistant/const.py."""

import ast
import re
import sys

NAMES = ("MAJOR_VERSION", "MINOR_VERSION", "PATCH_VERSION")

path = sys.argv[1] if len(sys.argv) > 1 else "ha-core/homeassistant/const.py"
with open(path, encoding="utf-8") as f:
    tree = ast.parse(f.read(), path)

values = {}
for node in tree.body:
    if isinstance(node, ast.AnnAssign):
        targets, value = [node.target], node.value
    elif isinstance(node, ast.Assign):
        targets, value = node.targets, node.value
    else:
        continue
    for target in targets:
        if isinstance(target, ast.Name) and target.id in NAMES:
            values[target.id] = ast.literal_eval(value)

missing = [name for name in NAMES if name not in values]
if missing:
    sys.exit(f"Errore: in {path} manca {', '.join(missing)}")

version = ".".join(str(values[name]) for name in NAMES)
# Solo release stabili (il ramo master di HA): niente beta o dev nel nome della release.
if not re.fullmatch(r"\d{4}\.\d{1,2}\.\d+", version):
    sys.exit(f"Errore: versione inattesa '{version}' in {path}")

print(version)
