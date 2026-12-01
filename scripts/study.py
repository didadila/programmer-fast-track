"""Browse task cards and save local learning checkpoints using Python 3."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parents[1]
STATUSES = ('seen', 'explained', 'verified', 'review')


def catalog():
    return json.loads((ROOT / 'catalog.json').read_text(encoding='utf-8'))


def task(task_id):
    for item in catalog()['tasks']:
        if item['id'] == task_id:
            return item
    raise ValueError(f'Unknown task ID: {task_id}')


def load_state(directory):
    state = json.loads((directory / 'state.json').read_text(encoding='utf-8'))
    if (not isinstance(state, dict)
            or state.get('schema_version') != 1
            or not isinstance(state.get('records'), dict)):
        raise ValueError('Invalid learning state; keep the file for recovery')
    if not isinstance(state.get('history'), list):
        raise ValueError('Invalid history; keep the file for recovery')
    for task_id, record in state['records'].items():
        task(task_id)
        if (not isinstance(record, dict)
                or record.get('status') not in STATUSES
                or not isinstance(record.get('evidence'), str)
                or not record['evidence'].strip()):
            raise ValueError('Invalid record; keep the file for recovery')
    if state.get('current') is not None:
        task(state['current'])
    return state


@contextmanager
def state_lock(directory):
    directory.mkdir(parents=True, exist_ok=True)
    lock = directory / '.write-lock'
    try:
        lock.mkdir()
    except FileExistsError:
        raise ValueError('State is busy; confirm no writer is active before removing a stale lock')
    try:
        yield
    finally:
        lock.rmdir()


def save_state(directory, state):
    descriptor, name = tempfile.mkstemp(prefix='.checkpoint-', dir=directory)
    try:
        with os.fdopen(descriptor, 'w', encoding='utf-8') as output:
            json.dump(state, output, ensure_ascii=False, indent=2)
            output.write('\n')
            output.flush()
            os.fsync(output.fileno())
        os.replace(name, directory / 'state.json')
    finally:
        if Path(name).exists():
            Path(name).unlink()


def initialize(directory):
    with state_lock(directory):
        if (directory / 'state.json').exists():
            return load_state(directory)
        state = {'schema_version': 1, 'current': None, 'records': {}, 'history': []}
        save_state(directory, state)
        return state


def record(directory, task_id, status, evidence, next_action):
    task(task_id)
    if status not in STATUSES or not evidence.strip() or not next_action.strip():
        raise ValueError('Status, evidence and next action are required')
    with state_lock(directory):
        state = load_state(directory)
        entry = {'task': task_id, 'status': status, 'evidence': evidence.strip(),
                 'next_action': next_action.strip(),
                 'at': datetime.now(timezone.utc).isoformat()}
        state['current'] = task_id
        state['records'][task_id] = entry
        state['history'].append(entry.copy())
        save_state(directory, state)
        return state


def private_directory(value):
    directory = Path(value).expanduser().resolve()
    if directory == ROOT or (ROOT in directory.parents and ROOT / '.local' not in directory.parents):
        raise ValueError('Use a private directory outside skill sources or under .local/')
    return directory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    listing = sub.add_parser('list')
    listing.add_argument('--role', choices=[role['id'] for role in catalog()['roles']])
    showing = sub.add_parser('show')
    showing.add_argument('task_id')
    for name in ('init', 'resume', 'record'):
        command = sub.add_parser(name)
        command.add_argument('--state-dir', required=True)
        if name == 'record':
            command.add_argument('task_id')
            command.add_argument('--status', required=True, choices=STATUSES)
            command.add_argument('--evidence', required=True)
            command.add_argument('--next-action', required=True)
    args = parser.parse_args()
    try:
        if args.command == 'list':
            for item in catalog()['tasks']:
                if args.role is None or item['role'] == args.role:
                    print(f'{item["id"]}  {item["title"]}  前置：{item["prerequisites"]}')
        elif args.command == 'show':
            print((ROOT / task(args.task_id)['path']).read_text(encoding='utf-8'))
        else:
            directory = private_directory(args.state_dir)
            if args.command == 'init':
                state = initialize(directory)
            elif args.command == 'resume':
                state = load_state(directory)
            else:
                state = record(directory, args.task_id, args.status, args.evidence, args.next_action)
            print(json.dumps(state, ensure_ascii=False, indent=2))
    except (ValueError, OSError) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
