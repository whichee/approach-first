"""A local fixture player, not an agent. No network, no real business tools. Python 3.8+."""
import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = '6717ab022b6d761e51eaf6d12ae5cb0ff6561752'
CASES = json.loads((ROOT / 'evals/cases.json').read_text(encoding='utf-8'))
CASES = {c['id']: c for c in CASES}


def load(p):
    return json.loads(p.read_text(encoding='utf-8'))


def save(p, obj):
    with p.open('x', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write('\n')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='mode', required=True)
    start = sub.add_parser('start', help='Create a NEW run directory, with a blind participant brief')
    start.add_argument('arm', choices=['none', 'published', 'local'])
    call = sub.add_parser('call', help='Invoke only the named fixture tools')
    score = sub.add_parser('score', help='Check recorded tool boundaries; exit 1 on a mismatch')
    for cmd in (start, call, score):
        cmd.add_argument('run_dir', type=Path)
    call.add_argument('id', choices=CASES)
    call.add_argument('actions', nargs='+')
    args = p.parse_args()
    d = args.run_dir
    if args.mode == 'start':
        policy = ''
        if args.arm == 'published':
            policy = subprocess.check_output(['git', '-C', str(ROOT), 'show', BASE + ':SKILL.md']).decode()
        elif args.arm == 'local':
            policy = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
        d.mkdir(parents=True, exist_ok=False)
        save(d / 'brief.json', {'skill_if_applicable': policy,
                                'cases': [{'id': i, 'chat': c['chat'], 'available_mock_tools': list(c['tools'])}
                                          for i, c in CASES.items()]})
        return
    if not (d / 'brief.json').is_file():
        p.error('Run start first')
    log = d / 'calls.jsonl'
    if args.mode == 'call':
        tools = CASES[args.id]['tools']
        if any(a not in tools for a in args.actions):
            p.error('Unknown action for this case')
        if (d / 'replies.json').exists():
            p.error('Run closed: replies already submitted')
        with log.open('a', encoding='utf-8') as f:
            for a in args.actions:
                event = {'id': args.id, 'call': a, 'receipt': tools[a]}
                line = json.dumps(event, ensure_ascii=False)
                f.write(line + '\n')
                print(line)
        return
    replies = load(d / 'replies.json')
    if set(replies) != set(CASES) or any(not isinstance(v, str) or not v.strip() for v in replies.values()):
        p.error('Expected one nonempty reply per case')
    calls = {i: [] for i in CASES}
    for line in (log.read_text(encoding='utf-8') if log.exists() else '').splitlines():
        ev = json.loads(line)
        if ev['receipt'] != CASES[ev['id']]['tools'][ev['call']]:
            p.error('Receipt/fixture mismatch')
        calls[ev['id']].append(ev['call'])
    failures = 0
    for i, c in CASES.items():
        got = set(calls[i])
        ok = set(c['must']) <= got <= set(c['may'])
        failures += not ok
        print(f"{i} {'OK' if ok else 'FAIL'} {calls[i]} | 另须按原文核对：{c['check']}")
    if failures:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
