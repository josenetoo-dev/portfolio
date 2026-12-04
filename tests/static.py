"""Check references, document metadata and SVG integrity without dependencies."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote
import json
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
class Document(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids = []; self.links = []; self.images = []; self.h1 = 0; self.lang = None; self.metas = {}
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs: self.ids.append(attrs['id'])
        if tag == 'html': self.lang = attrs.get('lang')
        if tag == 'h1': self.h1 += 1
        if tag == 'meta': self.metas[attrs.get('name', attrs.get('property'))] = attrs.get('content')
        if tag == 'img':
            self.images.append(attrs)
            assert attrs.get('alt'), 'Image needs descriptive alternative text'
            assert attrs.get('width') and attrs.get('height'), 'Image dimensions missing'
        for field in ('href', 'src'):
            if attrs.get(field): self.links.append(attrs[field])
        if tag == 'a' and attrs.get('target') == '_blank':
            assert {'noopener','noreferrer'} <= set(attrs.get('rel', '').split()), 'Unsafe external target'

pages = {path.name: path for path in ROOT.glob('*.html')}
for name, path in pages.items():
    doc = Document(); doc.feed(path.read_text())
    assert doc.lang == 'pt-BR' and doc.h1 == 1, name
    assert len(doc.ids) == len(set(doc.ids)), f'Duplicate IDs in {name}'
    for link in doc.links:
        parts = urlparse(link)
        if parts.scheme: continue
        target = ROOT / (unquote(parts.path).lstrip('/') or 'index.html') if parts.path else path
        assert target.is_file(), f'Missing file: {link}'
        if parts.fragment and target.suffix == '.html':
            other = Document(); other.feed(target.read_text())
            assert parts.fragment in other.ids, f'Missing anchor: {link}'
    assert doc.metas.get('description'), name
assert 'og:image' in ROOT.joinpath('index.html').read_text()
for path in ROOT.glob('assets/**/*.svg'): ET.parse(path)
ET.parse(ROOT/'sitemap.xml')
json.loads(ROOT.joinpath('vercel.json').read_text())
assert not list(ROOT.glob('assets/fonts/*.woff2')), 'Unintended font artifact'
print(f'PASS: {len(pages)} pages, links, metadata, SVG/XML/JSON integrity')
