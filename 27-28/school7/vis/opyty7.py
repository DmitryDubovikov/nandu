"""Вставка самостоятельных опытов в свёрнутые блоки учебника.

В Markdown под заголовком «Опыт · …» нужен один уникальный абзац.
Ему соответствует файл opyty/<тема>/01.js, 02.js, … в порядке чтения.
JS работает внутри одной функции вместе с common.js. Всё необходимое
попадает в .vis.json, так что готовые страницы работают без сети.
"""
from pathlib import Path
import re

BASE = Path(__file__).with_name('opyty')
COMMON = Path(__file__).resolve().parents[3] / '26-27' / 'school6' / 'vis' / 'opyty'
EXPERIMENT = re.compile(
    r'^<details>\s*<summary>Опыт · [^\n]+</summary>\s*(.*?)\s*</details>',
    re.M | re.S,
)


def dobavit(out, md, tema):
    """Ключи с «=» требуют совпадения со всем абзацем в tools/md2html.py."""
    texts = EXPERIMENT.findall(md)
    files = sorted((BASE / tema).glob('*.js'))
    expected = [f'{i:02d}.js' for i in range(1, len(texts) + 1)]
    if not texts or [p.name for p in files] != expected or len(texts) != md.count('<summary>Опыт · '):
        raise ValueError(f'{tema}: проверь блоки опытов и нумерацию файлов, ожидаются {expected}')
    css = (COMMON / 'opyty.css').read_text(encoding='utf-8')
    common = (COMMON / 'common.js').read_text(encoding='utf-8')
    for text, path in zip(texts, files):
        if not text or '\n\n' in text or md.count(text) != 1:
            raise ValueError(f'{path.name}: опыту нужен один уникальный абзац')
        anchor = '=' + re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', text)).strip()
        if anchor in out:
            raise ValueError(f'{path.name}: якорь уже занят, {anchor}')
        code = path.read_text(encoding='utf-8')
        out[anchor] = (
            f'<figure class="experiment" data-lab="{tema}-{path.stem}">'
            f'<style>\n{css}\n</style><div class="lab"></div>'
            f'<script>\n(() => {{\n{common}\n{code}\n}})();\n</script></figure>'
        )
