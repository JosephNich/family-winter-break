#!/usr/bin/env python3
"""Validate one quest chapter JSON (intermediate format, see SPEC.md). Usage: validate_chapter.py <chapter.json> [...]"""
import json, re, sys, math, os
Q = os.path.dirname(os.path.abspath(__file__))
ITEMS = set(l.strip() for l in open(os.path.join(Q, 'creative_items.txt')) if l.strip())
BLOCKS = set(l.strip() for l in open(os.path.join(Q, 'block_ids_from_lang.txt')) if l.strip())
DIMS = {'minecraft:overworld', 'minecraft:the_nether', 'minecraft:the_end', 'create_abyss:abyss', 'rocketnautics:moon', 'rocketnautics:deep_space'}
SLUG = re.compile(r'^[a-z0-9_]+$')
COINS = {16, 64, 128, 512}

def check(path):
    errs, warns = [], []
    try:
        c = json.load(open(path))
    except Exception as e:
        return [f'not valid JSON: {e}'], []
    for k in ('slug', 'order', 'title', 'subtitle', 'icon', 'quests'):
        if k not in c: errs.append(f'missing top-level key "{k}"')
    if errs: return errs, warns
    if not SLUG.match(c['slug']): errs.append('slug must match ^[a-z0-9_]+$')
    if c['icon'] not in ITEMS: errs.append(f'chapter icon {c["icon"]!r} is not a known item id')
    qs = c['quests']
    if not (8 <= len(qs) <= 15): errs.append(f'{len(qs)} quests; need 8-15')
    keys = [q.get('key') for q in qs]
    if len(set(keys)) != len(keys): errs.append('duplicate quest keys')
    finals = [q.get('key') for q in qs if q.get('final')]
    if len(finals) != 1: errs.append(f'need exactly one quest with "final": true, found {finals}')
    allowed_q = {'key', 'title', 'subtitle', 'description', 'icon', 'tasks', 'rewards', 'deps', 'x', 'y', 'final'}
    for q in qs:
        k = q.get('key', '?')
        extra = set(q) - allowed_q
        if extra: errs.append(f'{k}: unknown keys {sorted(extra)}')
        if not isinstance(k, str) or not SLUG.match(k): errs.append(f'{k}: key must match ^[a-z0-9_]+$')
        t = q.get('title', '')
        if not t or len(t) > 40: errs.append(f'{k}: title must be 1-40 chars')
        if len(q.get('subtitle', '')) > 70: errs.append(f'{k}: subtitle over 70 chars')
        d = q.get('description')
        if not isinstance(d, list) or not d or not all(isinstance(x, str) for x in d): errs.append(f'{k}: description must be a non-empty list of strings')
        else:
            if len(d) > 8: errs.append(f'{k}: description over 8 lines')
            for line in d:
                if len(line) > 220: errs.append(f'{k}: a description line is over 220 chars')
                if any(ord(ch) > 126 for ch in line): warns.append(f'{k}: non-ASCII character in description (use plain ASCII quotes/dashes)')
                if '&' in line or '\u00a7' in line: warns.append(f'{k}: formatting code in description')
        if 'icon' in q and q['icon'] not in ITEMS: errs.append(f'{k}: icon {q["icon"]!r} is not a known item id')
        ts = q.get('tasks') or []
        if not (1 <= len(ts) <= 3): errs.append(f'{k}: needs 1-3 tasks')
        for t in ts:
            ty = t.get('type')
            if ty == 'item':
                if t.get('item') not in ITEMS: errs.append(f'{k}: item {t.get("item")!r} is not a known item id')
                n = t.get('count', 1)
                if not isinstance(n, int) or not 1 <= n <= 999: errs.append(f'{k}: item count must be 1-999')
                if set(t) - {'type', 'item', 'count', 'title'}: errs.append(f'{k}: unknown keys in item task')
            elif ty == 'observe':
                b = t.get('block')
                if b not in BLOCKS: errs.append(f'{k}: block {b!r} is not a known block id')
                if set(t) - {'type', 'block', 'title'}: errs.append(f'{k}: unknown keys in observe task')
            elif ty == 'dimension':
                if t.get('dimension') not in DIMS: errs.append(f'{k}: dimension {t.get("dimension")!r} unknown; allowed {sorted(DIMS)}')
            elif ty == 'checkmark':
                if set(t) - {'type', 'title'}: errs.append(f'{k}: unknown keys in checkmark task')
            else:
                errs.append(f'{k}: unknown task type {ty!r}')
            if 'title' in t and (not t['title'] or len(t['title']) > 40): errs.append(f'{k}: task title must be 1-40 chars')
        if not any(t.get('type') != 'checkmark' for t in ts):
            warns.append(f'{k}: checkmark-only quest (fine only when the game cannot detect it)')
        rs = q.get('rewards') or []
        if len(rs) != 1 or rs[0].get('type') != 'coins' or rs[0].get('spurs') not in COINS:
            errs.append(f'{k}: rewards must be exactly [{{"type": "coins", "spurs": 16|64|128|512}}]')
        elif rs[0]['spurs'] == 512 and not q.get('final'): errs.append(f'{k}: 512 spurs is only for the final quest')
        elif q.get('final') and rs[0]['spurs'] != 512: errs.append(f'{k}: final quest pays 512 spurs')
        for dep in q.get('deps', []):
            if dep not in keys: errs.append(f'{k}: dependency {dep!r} is not a quest key in this chapter')
            if dep == k: errs.append(f'{k}: depends on itself')
        for ax in ('x', 'y'):
            if not isinstance(q.get(ax), (int, float)): errs.append(f'{k}: {ax} must be a number')
    # cycles
    graph = {q.get('key'): q.get('deps', []) for q in qs}
    state = {}
    def dfs(n):
        state[n] = 1
        for m in graph.get(n, []):
            if state.get(m) == 1: return True
            if state.get(m) is None and m in graph and dfs(m): return True
        state[n] = 2; return False
    if any(state.get(n) is None and dfs(n) for n in graph): errs.append('dependency cycle')
    # spacing
    pos = [(q.get('key'), q.get('x'), q.get('y')) for q in qs if isinstance(q.get('x'), (int, float)) and isinstance(q.get('y'), (int, float))]
    for i in range(len(pos)):
        for j in range(i + 1, len(pos)):
            if math.dist(pos[i][1:], pos[j][1:]) < 1.5: errs.append(f'quests {pos[i][0]} and {pos[j][0]} are closer than 1.5 grid units')
    return errs, warns

ok = True
for p in sys.argv[1:]:
    e, w = check(p)
    print(f'== {os.path.basename(p)}: {"OK" if not e else str(len(e)) + " error(s)"}' + (f', {len(w)} warning(s)' if w else ''))
    for x in e: print('  ERROR', x)
    for x in w: print('  warn ', x)
    ok &= not e
sys.exit(0 if ok else 1)
