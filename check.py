from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, 'Duplicate id'
            self.ids.add(attrs['id'])
        for key in ('href', 'src'):
            if key in attrs:
                self.links.append(attrs[key])

root = Path(__file__).parent / 'dist'
document = Document()
document.feed((root / 'index.html').read_text(encoding='utf-8'))
for link in document.links:
    if link.startswith('#'):
        assert link[1:] in document.ids, link
    elif not link.startswith(('https:', 'mailto:')):
        assert (root / unquote(link)).is_file(), link
assert (root / 'assets/CV-Lino-Alfredo-Nhabombe.pdf').read_bytes().startswith(b'%PDF')
print('Verified HTML, unique IDs, navigation anchors, local assets and PDF.')
