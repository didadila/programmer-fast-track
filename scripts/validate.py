"""Check that catalog entries, role relationships and task resources are usable."""

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def validate(root=ROOT):
    data = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
    roles = {role['id']: role for role in data['roles']}
    tasks = {task['id']: task for task in data['tasks']}
    assert len(roles) == len(data['roles']), 'Duplicate role ID'
    assert len(tasks) == len(data['tasks']), 'Duplicate task ID'
    for role_id, role in roles.items():
        assert set(role['related']) <= roles.keys(), f'Unknown role dependency: {role_id}'
        assert role['tasks'], f'Empty role: {role_id}'
        assert set(role['tasks']) == {t['id'] for t in tasks.values() if t['role'] == role_id}
    for task_id, item in tasks.items():
        assert item['role'] in roles, f'Unknown task role: {task_id}'
        page = (root / item['path']).read_text(encoding='utf-8')
        assert task_id in page
        for section in ('先知道什么', '极小事例', '处理流程', '难在哪里', '过关证据', '换个条件'):
            assert f'## {section}' in page, f'{task_id} missing {section}'
        assert '```mermaid' in page, f'No diagram: {task_id}'
        assert len(page) > 250, f'Empty content: {task_id}'
    for path in root.rglob('*.md'):
        if '.local' in path.parts:
            continue
        content = path.read_text(encoding='utf-8')
        assert content.count('```') % 2 == 0, f'Unclosed fence: {path}'
        for target in re.findall(r'\]\(([^)]+)\)', content):
            if '://' not in target and not target.startswith('#'):
                assert (path.parent / target.split('#')[0]).exists(), f'Broken link: {path}: {target}'
    return {'roles': len(roles), 'tasks': len(tasks)}


if __name__ == '__main__':
    print(json.dumps(validate(), ensure_ascii=False))
