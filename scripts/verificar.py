"""Verifica las referencias y el contenido del curso. Solo requiere Python 3.9+."""
from pathlib import Path
import json, re, struct
from urllib.parse import unquote
root = Path(__file__).resolve().parents[1]
links = 0
for doc in root.rglob('*.md'):
    if doc.relative_to(root).parts[0] in ('entregas', '.git'):
        continue
    body = doc.read_text(encoding='utf-8')
    assert body.count('<details>') == body.count('</details>'), doc
    for target in re.findall(r'\]\(([^)]+)\)', body):
        if target.startswith(('https:', 'http:', '#')):
            continue
        file = (doc.parent / unquote(target.split('#')[0])).resolve()
        assert root in file.parents and file.is_file(), (doc, target)
        links += 1
page = (root / 'Empezar.html').read_text(encoding='utf-8')
lessons = json.JSONDecoder().raw_decode(page.split('const lessons=',1)[1])[0]
assert len(lessons) == 51
answers, extra = set(), set()
for lesson in lessons:
    n = lesson['n']
    key = lesson['id']
    md = (root / f'lecciones/clase-{key}.md').read_text(encoding='utf-8')
    assert lesson['pages'] in md and lesson['focus'] in md
    assert len(lesson['ex']) == len(lesson['sol']) == md.count('<summary>Ver resolución ') == 5
    for i,(q,a) in enumerate(zip(lesson['ex'],lesson['sol']),1):
        assert q in md and f'Ver resolución {key}.{i}</summary>\n\n{a}' in md
        answers.add(a)
    for title, ref in lesson['links']:
        assert (root / ref.split('#')[0]).is_file(), ref
    for task in lesson['extra']:
        extra.add(task['num'])
        assert task['num'] in md
        target = re.search(r'\[' + task['num'] + r' [^\n]*?\]\((\.\./ejercicios/consignas/[^)]+)\)',md)[1]
        f = (root / 'lecciones'/target).resolve()
        a = f.read_text(encoding='utf-8')
        b = (root/'ejercicios/resultados'/f.parent.name/f.stem/'README.md').read_text(encoding='utf-8')
        assert all(task[field] in a and task[field] in b for field in ('ask','check','pages'))
        assert task['sol'] in b and task['review'] in b
    raw = (root / f'assets/tiras/{n:02}.png').read_bytes()
    assert struct.unpack('>II',raw[16:24]) == (lesson['width']*lesson['count'],lesson['height'])
    if lesson['ms']:
        assert len(lesson['ms']) == lesson['count']
        assert (root / f'assets/animaciones/{n:02}.gif').exists()
assert len(answers) == 255 and extra == {f'T{n:02}' for n in range(1,67)}
assert len(list((root/'ejercicios/consignas').glob('*/ej*.md'))) == len(extra)
assert len(list((root/'ejercicios/resultados').glob('*/ej*/README.md'))) == len(extra)
assert len(list((root/'videos').glob('PA*.mp4'))) == 18
assert len(list((root/'contenido/capitulos').glob('*.md'))) == 11
assert (root/'Carrera_Pixel_Art.pdf').read_bytes().startswith(b'%PDF')
print(f'{links} enlaces locales, 51 fichas, 255 resoluciones y 66 prácticos completos.')
