#!/usr/bin/env python3
"""Generate natural Japanese neural MP3 files from the site's lesson JSON (requires internet).

Run: pip install -r scripts/audio-requirements.txt && python scripts/generate_audio.py
All audio comes from the exact same structured lesson JSON, not a re-authored script.
"""
import hashlib
import json
import re
from html import unescape
from pathlib import Path
from xml.etree import ElementTree as ET
import asyncio
import edge_tts

VOICE = "ja-JP-NanamiNeural"
VOICE_VERSION = "neural-nanami-v1"

async def synthesize(text, path):
    await edge_tts.Communicate(text, VOICE, rate="+0%", pitch="+0Hz").save(str(path))

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'audio'
OUT.mkdir(exist_ok=True)
DB = json.loads((ROOT / 'data/lessons.json').read_text(encoding='utf-8'))

def plain(html):
    # Ruby annotations are for display only, not spoken twice.
    html = re.sub(r'<rt>.*?</rt>', '', html, flags=re.S)
    return unescape(re.sub(r'<[^>]+>', '', html)).strip()

def texts():
    for lesson in DB['lessons']:
        for article in lesson.get('articles', []):
            lines = [plain(s['html']) for s in article.get('sentences', [])]
            for line in lines:
                if line: yield line
            if lines: yield '\n'.join(lines)
        for w in lesson.get('words', []):
            yield w.get('reading') or w['jp']
        for w in lesson.get('series', {}).get('words', []):
            yield w.get('reading') or w['jp']
    for row in ('あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをん',
                'アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン'):
        yield from row

mapping = {}
failed = []
for i, text in enumerate(dict.fromkeys(t.strip() for t in texts() if t and t.strip()), 1):
    key = hashlib.sha256((VOICE_VERSION + ':' + text).encode('utf-8')).hexdigest()[:24]
    path = OUT / (key + '.mp3')
    if not path.exists() or path.stat().st_size < 100:
        try:
            asyncio.run(synthesize(text, path))
        except Exception as exc:
            failed.append((text[:40], str(exc)))
            continue
    mapping[text] = 'audio/' + path.name
    print(f'{i}: {text[:24]}', flush=True)
(OUT / 'index.json').write_text(json.dumps(mapping, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(f'Available MP3: {len(mapping)}; failures: {len(failed)}')
if failed:
    for t, err in failed[:5]: print('ERROR:', t, err)
    raise SystemExit(1)
