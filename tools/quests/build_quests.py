#!/usr/bin/env python3
"""Convert quest chapter JSON (see SPEC.md) into FTB Quests 2101 files.

Usage: build_quests.py <chapters_dir> <out_dir>
Writes <out_dir>/data.snbt, chapter_groups.snbt, chapters/<slug>.snbt and lang/en_us.snbt.
IDs are derived from the chapter slug and quest key, so rebuilding keeps players' progress.
"""
import glob, hashlib, json, os, sys

COINS = [('numismatics:cog', 64), ('numismatics:sprocket', 16), ('numismatics:bevel', 8), ('numismatics:spur', 1)]
SEEN = {}


def oid(*parts):
    h = hashlib.sha256(('family-winter-break/' + '/'.join(parts)).encode()).hexdigest()[:16].upper()
    h = '%X' % (int(h[0], 16) & 0x7) + h[1:]  # keep it a positive long
    if h in SEEN and SEEN[h] != parts:
        sys.exit(f'id collision {h}: {parts} vs {SEEN[h]}')
    SEEN[h] = parts
    return h


def s(v):
    return '"' + v.replace('\\', '\\\\').replace('"', '\\"') + '"'


def dbl(v):
    return repr(float(v)) + 'd'


def coins(spurs):
    out, left = [], spurs
    for item, val in COINS:
        n, left = divmod(left, val)
        if n:
            out.append((item, n))
    return out


def task_snbt(t, tid):
    ty = t['type']
    if ty == 'item':
        f = [f'id: "{tid}"', f'item: {{ count: 1, id: {s(t["item"])} }}', 'type: "item"']
        if t.get('count', 1) > 1:
            f.insert(0, f'count: {int(t["count"])}L')
    elif ty == 'observe':
        f = [f'id: "{tid}"', 'observation_type: "block"', 'observe_type: 0', 'timer: 0L', f'to_observe: {s(t["block"])}', 'type: "observation"']
    elif ty == 'dimension':
        f = [f'dimension: {s(t["dimension"])}', f'id: "{tid}"', 'type: "dimension"']
    elif ty == 'checkmark':
        f = [f'id: "{tid}"', 'type: "checkmark"']
    else:
        raise ValueError(ty)
    return '{\n\t\t\t\t' + '\n\t\t\t\t'.join(f) + '\n\t\t\t}'


def build(chapters_dir, out):
    os.makedirs(os.path.join(out, 'chapters'), exist_ok=True)
    os.makedirs(os.path.join(out, 'lang'), exist_ok=True)
    lang = {}
    files = sorted(glob.glob(os.path.join(chapters_dir, '*.json')))
    total_q = 0
    for path in files:
        c = json.load(open(path))
        slug = c['slug']
        cid = oid(slug)
        lang[f'chapter.{cid}.title'] = c['title']
        if c.get('subtitle'):
            lang[f'chapter.{cid}.chapter_subtitle'] = [c['subtitle']]
        qid = {q['key']: oid(slug, q['key']) for q in c['quests']}
        qblocks = []
        for q in c['quests']:
            k = q['key']
            i = qid[k]
            total_q += 1
            lang[f'quest.{i}.title'] = q['title']
            if q.get('subtitle'):
                lang[f'quest.{i}.quest_subtitle'] = q['subtitle']
            for line in q['description']:
                if line.lstrip().startswith(('{', '[')):
                    sys.exit(f'{slug}/{k}: a description line starts with {{ or [ (FTB Quests reads that as a JSON text component)')
            lang[f'quest.{i}.quest_desc'] = q['description']
            f = []
            if q.get('deps'):
                f.append('dependencies: [' + ', '.join(f'"{qid[d]}"' for d in q['deps']) + ']')
            if q.get('icon'):
                f.append(f'icon: {{ id: {s(q["icon"])} }}')
            f.append(f'id: "{i}"')
            rewards = []
            for ri, r in enumerate(q['rewards']):
                for ci, (item, n) in enumerate(coins(r['spurs'])):
                    rid = oid(slug, k, 'reward', str(ri), str(ci))
                    parts = ([f'count: {n}'] if n > 1 else []) + [f'id: "{rid}"', f'item: {{ count: 1, id: "{item}" }}', 'type: "item"']
                    rewards.append('{ ' + ', '.join(parts) + ' }')
            f.append('rewards: [' + ', '.join(rewards) + ']')
            if q.get('final'):
                f.append('shape: "gear"')
                f.append('size: 1.5d')
            tasks = []
            for ti, t in enumerate(q['tasks']):
                tid = oid(slug, k, 'task', str(ti))
                tasks.append(task_snbt(t, tid))
                if t.get('title'):
                    lang[f'task.{tid}.title'] = t['title']
            f.append('tasks: [' + ''.join(tasks) + ']')
            f.append(f'x: {dbl(q["x"])}')
            f.append(f'y: {dbl(q["y"])}')
            qblocks.append('\t\t{\n\t\t\t' + '\n\t\t\t'.join(f) + '\n\t\t}')
        body = [
            'default_hide_dependency_lines: false',
            'default_quest_shape: ""',
            f'filename: {s(slug)}',
            'group: ""',
            f'icon: {{ id: {s(c["icon"])} }}',
            f'id: "{cid}"',
            'images: [ ]',
            f'order_index: {int(c["order"])}',
            'quest_links: [ ]',
            'quests: [\n' + '\n'.join(qblocks) + '\n\t]',
        ]
        with open(os.path.join(out, 'chapters', slug + '.snbt'), 'w') as fh:
            fh.write('{\n\t' + '\n\t'.join(body) + '\n}\n')
    # lang file
    lines = []
    for key in sorted(lang):
        v = lang[key]
        if isinstance(v, list):
            if len(v) == 1:
                lines.append(f'\t{key}: [{s(v[0])}]')
            else:
                lines.append(f'\t{key}: [\n' + '\n'.join('\t\t' + s(x) for x in v) + '\n\t]')
        else:
            lines.append(f'\t{key}: {s(v)}')
    with open(os.path.join(out, 'lang', 'en_us.snbt'), 'w') as fh:
        fh.write('{\n' + '\n'.join(lines) + '\n}\n')
    with open(os.path.join(out, 'chapter_groups.snbt'), 'w') as fh:
        fh.write('{\n\tchapter_groups: [ ]\n}\n')
    data = '''{
	default_autoclaim_rewards: "disabled"
	default_consume_items: false
	default_quest_disable_jei: false
	default_quest_shape: "circle"
	default_reward_team: false
	detection_delay: 20
	disable_gui: false
	drop_book_on_death: false
	drop_loot_crates: false
	emergency_items_cooldown: 300
	fallback_locale: "en_us"
	grid_scale: 0.5d
	hide_excluded_quests: false
	lock_message: ""
	loot_crate_no_drop: {
		boss: 0
		monster: 600
		passive: 4000
	}
	pause_game: false
	presets: { }
	progression_mode: "flexible"
	show_lock_icons: false
	verify_on_load: false
	version: 13
}
'''
    with open(os.path.join(out, 'data.snbt'), 'w') as fh:
        fh.write(data)
    print(f'built {len(files)} chapters, {total_q} quests, {len(lang)} lang entries -> {out}')


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
