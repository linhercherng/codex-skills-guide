"""Check publishable files, catalog coverage and local HTML links."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import re

ROOT = Path(__file__).resolve().parent.parent
data = json.loads((ROOT/'data/catalog.json').read_text(encoding='utf-8'))
assert data['skills'] and data['tools']
assert len({s['name'] for s in data['skills']}) == len(data['skills'])
assert {'tooljet','impeccable','jarvis','revealjs'} <= {t['id'] for t in data['tools']}
assert 'impeccable' in {s['name'] for s in data['skills']}
for item in data['skills']+data['tools']:
    assert item['source'] is None or item['source'].startswith('https://')

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('href','src') and value:
                self.urls.append(value)

patterns = [
    re.compile(r'(?:sk-(?:proj-)?[A-Za-z0-9_-]{24,}|hf_[A-Za-z0-9]{24,}|gh[opusr]_[A-Za-z0-9]{24,}|github_pat_[A-Za-z0-9_]{24,})'),
    re.compile(r'file:[/]{3}|[A-Z]:[/\\]Users[/\\]'),
    re.compile(r'(?:LOCKBOX_MASTER_KEY|SECRET_KEY_BASE)\s*=\s*[a-f0-9]{32,}'),
]
checked = 0
for file in ROOT.rglob('*'):
    if not file.is_file() or '.git' in file.relative_to(ROOT).parts:
        continue
    assert file.name not in {'.env','config.toml','hooks.json'}, str(file)
    assert file.suffix.lower() not in {'.pem','.key','.exe','.dll','.wav','.mp3','.db','.sqlite'}, str(file)
    if file.suffix.lower() not in {'.html','.css','.js','.json','.md','.py','.txt'}:
        continue
    text = file.read_text(encoding='utf-8')
    for pattern in patterns:
        assert not pattern.search(text), f'Private path or credential pattern: {file.relative_to(ROOT)}'
    if file.suffix == '.html':
        links = Links(); links.feed(text)
        for url in links.urls:
            parsed = urlsplit(url)
            if parsed.scheme or not parsed.path:
                continue
            target = (ROOT if parsed.path.startswith('/') else file.parent)/unquote(parsed.path.lstrip('/'))
            target = target.resolve()
            assert target.is_relative_to(ROOT), str(target)
            assert target.exists(), f'Broken link: {file.relative_to(ROOT)} -> {url}'
    checked += 1
print(json.dumps({'passed':True,'skills':len(data['skills']),'tools':len(data['tools']),
                  'text_files_checked':checked,'private_paths_or_credentials_found':False}))
