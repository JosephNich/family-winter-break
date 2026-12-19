#!/usr/bin/env python3
"""Regenerate the mod table in README.md from mods/*.pw.toml.

Run from the repo root after adding or removing mods:  python3 tools/modlist.py
It replaces everything between the MODLIST markers in README.md.
"""
import glob, os, re, tomllib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = '<!-- MODLIST:START -->', '<!-- MODLIST:END -->'
SIDES = {'both': 'Both', 'client': 'Client only', 'server': 'Server only'}

rows = []
for path in glob.glob(os.path.join(ROOT, 'mods', '*.pw.toml')):
    t = tomllib.load(open(path, 'rb'))
    up = t.get('update', {})
    if 'modrinth' in up:
        src = f"[Modrinth](https://modrinth.com/mod/{up['modrinth']['mod-id']})"
    elif 'curseforge' in up:
        src = f"[CurseForge](https://www.curseforge.com/projects/{up['curseforge']['project-id']})"
    else:
        src = 'Direct download'
    pin = ' (pinned)' if t.get('pin') else ''
    rows.append((t['name'].lower(), f"| {t['name']} | `{t['filename']}`{pin} | {src} | {SIDES.get(t.get('side', 'both'), t.get('side'))} |"))
rows.sort()
table = '\n'.join([f'{len(rows)} files, including the libraries other mods need.', '', '| Mod | File | From | Installs on |', '| --- | --- | --- | --- |'] + [r for _, r in rows])
readme = os.path.join(ROOT, 'README.md')
text = open(readme).read()
new = re.sub(re.escape(START) + '.*?' + re.escape(END), START + '\n' + table + '\n' + END, text, flags=re.S)
open(readme, 'w').write(new)
print(f'README mod list updated: {len(rows)} entries')
