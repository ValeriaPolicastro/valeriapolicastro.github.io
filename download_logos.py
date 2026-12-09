"""Optionally cache the remote logos locally. Run with Internet access."""
import html
import json
from pathlib import Path
from urllib.request import Request, urlopen

root = Path(__file__).resolve().parent
sources = json.loads((root / 'logo_sources.json').read_text(encoding='utf-8'))
for name, url in sources.items():
    try:
        req = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urlopen(req, timeout=20) as response:
            data = response.read()
        if data.startswith(b'\x89PNG\r\n\x1a\n'):
            ext = '.png'
        elif data.startswith(b'\xff\xd8\xff'):
            ext = '.jpg'
        elif data[:4] == b'RIFF' and data[8:12] == b'WEBP':
            ext = '.webp'
        else:
            raise ValueError('Response was not a supported image')
        rel = f'immagini/{name}{ext}'
        (root / rel).write_bytes(data)
        for page in [root / 'software.qmd', root / 'collaborations.qmd']:
            text = page.read_text(encoding='utf-8')
            text = text.replace(html.escape(url, quote=True), rel).replace(url, rel)
            page.write_text(text, encoding='utf-8')
        print(f'Saved {rel}')
    except Exception as exc:
        print(f'{name}: kept remote source ({exc})')
