from html.parser import HTMLParser
from pathlib import Path
import unittest
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
PAGES = [
    ROOT / 'index.html', ROOT / 'en/index.html', ROOT / '404.html',
    *sorted((ROOT / 'note').glob('*.html')),
    *sorted((ROOT / 'progetti').glob('*.html')),
]


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = []
        self.references = []
        self.headings = 0
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attributes):
        data = dict(attributes)
        if 'id' in data:
            self.ids.append(data['id'])
        if tag in ('script', 'img') and 'src' in data:
            self.references.append(data['src'])
        if tag in ('link', 'a') and 'href' in data:
            self.references.append(data['href'])
        if tag == 'h1':
            self.headings += 1


class Site(unittest.TestCase):
    def test_unique_ids_and_main_heading(self):
        for page in PAGES:
            with self.subTest(page=page):
                doc = Document(page)
                self.assertEqual(len(doc.ids), len(set(doc.ids)))
                self.assertEqual(doc.headings, 1)

    def test_local_references_and_fragments(self):
        for page in PAGES:
            for reference in Document(page).references:
                url = urlsplit(reference)
                if url.scheme or url.netloc:
                    continue
                with self.subTest(page=page, reference=reference):
                    target = page
                    if url.path.startswith('/'):
                        target = ROOT / url.path.lstrip('/')
                    elif url.path:
                        target = page.parent / url.path
                    if target.is_dir():
                        target = target / 'index.html'
                    self.assertTrue(target.is_file())
                    if url.fragment:
                        self.assertIn(url.fragment, Document(target).ids)

    def test_home_metadata_and_progressive_enhancement(self):
        for page in PAGES[:2]:
            source = page.read_text(encoding='utf-8')
            with self.subTest(page=page):
                self.assertIn('href="#esperienza"', source)
                self.assertIn('href="mailto:', source)
                self.assertIn('name="description"', source)
                self.assertIn('application/ld+json', source)
                self.assertIn('HELLO FROM RAM', source)
                self.assertIn('Z80 MiniOS 1.1 / CF', source)
                self.assertNotIn('src="https://', source)
                self.assertNotIn('href="https://fonts.', source)
                self.assertEqual(source.count('<article class="project"'), source.count('<figure class="proof'))
                preview = source.split('property="og:image" content="https://aresbortolussi.github.io/')[1].split('"')[0]
                self.assertTrue((ROOT / preview).is_file())
        self.assertNotIn('@import', (ROOT / 'assets/modern/site.css').read_text())


if __name__ == '__main__':
    unittest.main()
