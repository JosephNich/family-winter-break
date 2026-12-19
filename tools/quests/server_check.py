#!/usr/bin/env python3
"""Make console commands that make the server parse every block and dimension id used in the quest chapters,
or (with --parse <log>) report the ids the server rejected.
Usage: server_check.py <chapters_dir> <commands_out>   |   server_check.py <chapters_dir> --parse <server_log>"""
import glob, json, os, re, sys
chs = sorted(glob.glob(os.path.join(sys.argv[1], '*.json')))
blocks, dims, items = set(), set(), set()
for p in chs:
    for q in json.load(open(p))['quests']:
        for t in q['tasks']:
            if t['type'] == 'observe': blocks.add(t['block'])
            if t['type'] == 'dimension': dims.add(t['dimension'])
            if t['type'] == 'item': items.add(t['item'])
if sys.argv[2] != '--parse':
    with open(sys.argv[2], 'w') as f:
        for b in sorted(blocks): f.write(f'execute if block 0 0 0 {b}\n')
        for d in sorted(dims): f.write(f'execute in {d} run time query daytime\n')
        for i in sorted(items): f.write(f'clear @a {i} 0\n')
    print(f'{len(blocks)} blocks, {len(dims)} dimensions, {len(items)} items -> {sys.argv[2]}')
else:
    log = re.sub(r'\x1b\[[0-9;]*m', '', open(sys.argv[3], errors='replace').read())
    bad = re.findall(r"(Unknown (?:block type|item|dimension)[^\n]*|Invalid [^\n]*dimension[^\n]*)", log)
    print(f'checked {len(blocks)} blocks, {len(dims)} dimensions, {len(items)} items; rejected: {len(bad)}')
    for b in bad: print('  ', b[:200])
