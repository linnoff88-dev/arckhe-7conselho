#!/usr/bin/env python3
"""Validaçêo estrutural local, sem rede ou chamadas de modelos."""
import json
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.tags = Counter()
        self.ids = []
        self.links = []
        self.images = []
        self.lang = None
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags[tag] += 1
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'html':
            self.lang = attrs.get('lang')
        if tag == 'a' and 'href' in attrs:
            self.links.append(attrs['href'])
        if tag == 'img':
            assert attrs.get('alt'), f'Imagem sem alt: {self.path}'
            self.images.append(attrs['src'])


def main():
    data = json.loads((ROOT / 'conselhos.json').read_text())
    assert data['version'] == (ROOT / 'VERSION').read_text().strip()
    assert {b['id'] for b in data['conselhos']} == {'original', 'ia', 'futuro', 'gestao'}
    profiles = []
    for board in data['conselhos']:
        assert len(board['perfis']) == 7, board['id']
        for profile in board['perfis']:
            path = ROOT / 'skills/arckhe-7conselho/references' / profile['arquivo']
            assert path.is_file(), path
            assert profile['nome'] in path.read_text(), profile
            profiles.append(profile['nome'])
    assert len(profiles) == len(set(profiles)) == 28
    for path in (ROOT / 'skills').rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
            if not urlsplit(target).scheme:
                assert (path.parent / target.split('#')[0]).exists(), (path, target)
    pages = [Page(ROOT / p) for p in ('guia/index.html', 'guia/en/index.html', 'guia/es/index.html')]
    for page, lang in zip(pages, ('pt-BR', 'en', 'es')):
        assert page.lang == lang, page.path
        assert len(page.ids) == len(set(page.ids)), page.path
        assert not re.search(r'\{\{[^}]+\}\}', page.path.read_text()), page.path
        for name in profiles:
            assert name in page.path.read_text(), (page.path, name)
        for tag in ('section', 'article', 'div', 'li', 'pre', 'img'):
            assert page.tags[tag] == pages[0].tags[tag], (lang, tag)
        for target in page.links + page.images:
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            if not url.path:
                assert unquote(url.fragment) in page.ids, target
            else:
                path = (page.path.parent / unquote(url.path)).resolve()
                assert path.exists(), (page.path, path)
        for suffix in ('README.md', 'README.en.md', 'README.es.md'):
            assert (ROOT / suffix).is_file(), suffix
    for runtime in ('.agents', '.claude'):
        assert (ROOT / runtime / 'skills/arckhe-7conselho/SKILL.md').is_file()
    print('OK: 4 conselhos, 28 perfis, referências locais e 3 guias com recursos válidos.')


if __name__ == '__main__':
    main()
