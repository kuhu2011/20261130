"""检查本知识库相对链接、知识页元数据、索引覆盖与入链（仅标准库）。"""
from pathlib import Path
import json
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
errors = []
knowledge = [p for kind in ('entities', 'concepts', 'sources', 'syntheses')
             for p in (ROOT / 'wiki' / kind).glob('*.md') if p.name != 'README.md']
index = (ROOT / 'wiki/index.md').read_text()
inbound = {p.resolve(): set() for p in knowledge}
for p in ROOT.rglob('*.md'):
    relative = p.relative_to(ROOT)
    if '.git' in relative.parts or relative.parts[0] in ('raw', 'templates'):
        continue  # 原始快照保持不变；模板包含待填写占位符。
    text = re.sub(r'```.*?```', '', p.read_text(), flags=re.S)
    for link in re.findall(r'\]\(([^)]+)\)', text):
        if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', link) or link.startswith('#'):
            continue
        target = (p.parent / unquote(link.split('#')[0])).resolve()
        if not target.exists():
            errors.append(f'断链 {relative}: {link}')
        if target in inbound and target != p.resolve():
            inbound[target].add(str(relative))
for p in knowledge:
    text = p.read_text()
    match = re.match(r'^---\n(.*?)\n---', text, re.S)
    meta = dict(re.findall(r'^(\w+):\s*(.*)$', match[1], re.M)) if match else {}
    for field in ('title', 'type', 'created', 'updated', 'status', 'tags', 'sources'):
        if field not in meta:
            errors.append(f'缺少 {field}: {p.relative_to(ROOT)}')
    if meta.get('type') not in ('entity', 'concept', 'source', 'synthesis'):
        errors.append(f'类型无效: {p.relative_to(ROOT)}')
    if meta.get('status') not in ('draft', 'reviewed', 'archived'):
        errors.append(f'状态无效: {p.relative_to(ROOT)}')
    try:
        sources = json.loads(meta.get('sources', '[]'))
        for source in sources:
            if not (ROOT / source).is_file():
                errors.append(f'来源不存在: {p.relative_to(ROOT)} -> {source}')
    except (ValueError, TypeError):
        errors.append(f'sources 应为 JSON 兼容的 YAML 列表: {p.relative_to(ROOT)}')
    if f']({p.relative_to(ROOT / "wiki").as_posix()})' not in index:
        errors.append(f'索引遗漏: {p.relative_to(ROOT)}')
    if not inbound[p.resolve()]:
        errors.append(f'没有入链: {p.relative_to(ROOT)}')
    if '## 关联连接' not in text:
        errors.append(f'缺少关联连接: {p.relative_to(ROOT)}')
print('\n'.join(errors) if errors else f'检查通过：{len(knowledge)} 个知识页；文件链接、必填字段、来源、索引及入链有效。')
sys.exit(bool(errors))
