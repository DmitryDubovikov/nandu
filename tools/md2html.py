#!/usr/bin/env python3
"""MD-учебник курса → HTML-учебник (сплошной скролл, ¼ сухой остаток | ¾ изложение).

Перенос текста дословный: конвертер не сочиняет и не сокращает.
Визуальный слой навешивается отдельно — словарём VISUALS в файле-надстройке.
Проверка переноса: python3 tools/md2html.py --check src.md out.html
"""
import re, sys, os, html, json, unicodedata

# ——————————————————————————— разбор markdown ———————————————————————————

def subs(s):
    """Нижний индекс словом или именем фигуры: S_{оценок}, N_{учеников}, S_{ABC} → <sub> (решение родителя 3.11.2026)."""
    return re.sub(r'_\{([а-яёА-ЯЁA-Za-z]+)\}', r'<sub>\1</sub>', s)

def inline(s):
    s = html.escape(s, quote=False)
    # <small>…</small> — мелкая расшифровка под формулой (какие именно варианты стоят за слагаемыми)
    s = re.sub(r'&lt;small&gt;(.+?)&lt;/small&gt;', r'<small>\1</small>', s)
    s = subs(s)
    # показатель-буква «2ˣ»: сам значок вдвое мельче степени-цифры, в строке его не разобрать
    s = re.sub('[ˣⁿᵏ]', r'<span style="font-size:1.5em;line-height:0">\g<0></span>', s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    # ссылка [текст](файл.html) — на соседнюю страницу или другой собранный HTML (пакеты этапа Г → образец типа)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+\.html(?:#[^)\s]*)?)\)', r'<a href="\2">\1</a>', s)
    if STACK_FRACTIONS:
        s = stack_fractions(s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'<em>\1</em>', s)
    # цветные ручки работают и в строках-формулах: операнд одного цвета в формуле и там, где его считают
    if any(c in s for c in '⟦⟪⦃⦅⟬'):
        s = pens(s)
    return s

STACK_FRACTIONS = False     # включается для школьных учебников (math5_*, math6_*, math7_*): см. build_pages
VULGAR = {'½': '1/2', '⅓': '1/3', '⅔': '2/3', '¼': '1/4', '¾': '3/4', '⅕': '1/5', '⅖': '2/5', '⅗': '3/5',
          '⅘': '4/5', '⅙': '1/6', '⅚': '5/6', '⅛': '1/8', '⅜': '3/8', '⅝': '5/8', '⅞': '7/8'}

FRAC_CSS = '''  /* учебники 5 класса: формула в строке — шрифтом текста, дробь столбиком, цифры не мельче цифр текста */
  code{font:500 17px var(--sans);padding:1px 6px}
  code .fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;font:600 16px/1.08 var(--sans);margin:0 2px}
  code .fn{border-bottom:1.8px solid currentColor;padding:0 3px 1px} code .fd{padding:1px 3px 0}
  code .fw{font:600 18px var(--sans);margin-right:1px}
'''

def stack_fractions(s):
    """Дробь в строке текста — столбиком, как в тетради (решение родителя 25.10.2026).

    Значок «½» в моноширинном шрифте выходил вдвое мельче цифр, а «3/5» в коде — мелким наклонным
    рядом. Внутри <code> каждая дробь a/b и каждый значок ½ становятся числителем над чертой;
    смешанное число «2½» или «2 3/100» — целой частью и дробью рядом. Числа и их порядок те же,
    поэтому сверка текста (слова) не меняется.
    """
    def fr(n, d):
        return f'<span class="fr"><span class="fn">{n}</span><span class="fd">{d}</span></span>'

    def code(m):
        c = m.group(1)
        c = re.sub('([0-9]*)([' + ''.join(VULGAR) + '])',
                   lambda v: (f'<span class="fw">{v.group(1)}</span>' if v.group(1) else '')
                   + fr(*VULGAR[v.group(2)].split('/')), c)
        c = re.sub(r'(?<![0-9/,])([0-9]+) ([0-9]+)/([0-9]+)(?![0-9/])',
                   lambda v: f'<span class="fw">{v.group(1)}</span>' + fr(v.group(2), v.group(3)), c)
        c = re.sub(r'(?<![0-9/,])([0-9]+)/([0-9]+)(?![0-9/,])', lambda v: fr(v.group(1), v.group(2)), c)
        return f'<code>{c}</code>'
    return re.sub(r'<code>(.*?)</code>', code, s)

def pens(s):
    """Цветные ручки в системе: ⟦…⟧ — подставляемое, ⟪…⟫ — общее у двух уравнений.

    Ещё три ручки для разных идей в одной системе: ⦃…⦄ — золотая, ⦅…⦆ — зелёная, ⟬…⟭ — фиолетовая.
    """
    s = re.sub(r'⟦(.+?)⟧', r'<span class="pen1">\1</span>', s)
    s = re.sub(r'⟪(.+?)⟫', r'<span class="pen2">\1</span>', s)
    s = re.sub(r'⦃(.+?)⦄', r'<span class="pen3">\1</span>', s)
    s = re.sub(r'⦅(.+?)⦆', r'<span class="pen4">\1</span>', s)
    s = re.sub(r'⟬(.+?)⟭', r'<span class="pen5">\1</span>', s)
    return re.sub(r'(?m)^(найдено:.*)$', r'<span class="found">\1</span>', s)

def plain(s):
    """Текст заголовка без разметки — для <title>, ссылок и меток навигации.

    Заголовки глав в ключах набраны с курсивом («№1 — чайная лавка *(Т1′: …)*»),
    и пока они шли через html.escape, звёздочки печатались как есть.
    """
    s = re.sub(r'`([^`]+)`', r'\1', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'\1', s)
    s = re.sub(r'(?<!\*)\*([^*\n]+)\*(?!\*)', r'\1', s)
    return s


FORMULA = re.compile(r'^[0-9A-Za-zА-Яа-яЁё\s()+\-−–·×÷:=,.…\'’≠≤≥<>/√²³⁰¹⁴⁵⁶⁷⁸⁹ⁿ₀₁₂₃₄₅₆₇₈₉ₖ^_{}|⋮⇔⇒⟦⟧⟪⟫⦃⦄⦅⦆⟬⟭]+$')

def is_formula(line):
    """Формула с меткой уравнения в конце: «3 · S = 55 + 2 · x      (*)» — метка (*), (**) не мешает признать формулу
    (родитель 3.11.2026, №14: на уравнение, к которому возвращаются издалека, ссылаются по метке)."""
    t = line.strip()
    if t.startswith('<small>'):    # мелкая расшифровка — не формула, даже если состоит из «формульных» символов
        return None
    m = re.fullmatch(r'([^*].*\S)\s+(\(\*{1,3}\))', t)
    if m:
        r = _is_formula(m.group(1))
        return r + '\u2003\u2003\u2003' + m.group(2) if r else None
    return _is_formula(line)


def _is_formula(line):
    """Строка-формула (правило 10: формула стоит на своей строке).

    Признаются: **жирная** строка, `строка в бэктиках`, голая строка-выражение.
    Допускается короткая оговорка в скобках: **10a + b** (a ≠ 0).
    """
    t = line.strip()
    tail = ''
    m = re.fullmatch(r'((?:\*\*[^*]+\*\*)|(?:`[^`]+`))\s*(\([^()]{,60}\))', t)
    if m:
        t, tail = m.group(1), ' ' + m.group(2)
    marked = False
    m = re.fullmatch(r'\*\*([^*]+)\*\*', t) or re.fullmatch(r'`([^`]+)`', t)
    if m:
        t, marked = m.group(1).strip(), True

    if is_prose(t):
        return None
    if len(t) > 90 or len(t.split()) > 30:
        return None
    if marked:
        if re.search(r'[=≤≥<>·→⋮⇔]', t):
            return t + tail
        # выражение без знака отношения: «100a + 10b + c»
        if re.search(r'[+−:]', t) and re.search(r'\d', t) and len(t.split()) <= 10:
            return t + tail
        return None
    # голая строка без разметки — требования строже
    if not re.search(r'[=≤≥⋮⇔]', t) or '. ' in t or '—' in t:
        return None
    return t + tail if FORMULA.match(t) else None


def is_prose(t):
    """Фраза, а не формула: точка в конце, кавычки, двоеточие, союз-хвост."""
    if t.endswith(('.', '!', '?', ':', ';', ',')):
        return True
    # Ёлочки — признак прозы только там, где нет знака отношения: строка
    # P(блока «A, B, C, D, A, B») = 288 — это запись, а не фраза, и терять
    # из-за кавычек в имени фигуры итог задачи нельзя.
    if re.search(r'[«»„“”]', t) and not re.search(r'[=≤≥]', t):
        return True
    if ',' in t and re.search(r'[а-яё]{4,}$', t.lower()):
        return True
    if re.search(r',\s+(и|а|но|значит|поэтому|тогда)\s', t.lower()):
        return True
    return False


def parse(md):
    lines = md.split('\n')
    blocks, i = [], 0
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1; continue
        if s == '---':
            blocks.append(('hr', '')); i += 1; continue
        if s.startswith(':::priem'):
            # рамка «приём сработал»: :::priem <крючок> … ::: — точка решения, где приём разбивает задачу на подзадачи
            j = i + 1; buf = []
            while j < len(lines) and lines[j].strip() != ':::':
                buf.append(lines[j]); j += 1
            blocks.append(('box', 'Приём: ' + s[8:].strip() + '\x1f' + '\n'.join(buf))); i = j + 1; continue
        if s.startswith(':::box'):
            # врезка: :::box <ярлык> … ::: — общий приём, не относящийся к задаче, внутри решения
            j = i + 1; buf = []
            while j < len(lines) and lines[j].strip() != ':::':
                buf.append(lines[j]); j += 1
            blocks.append(('box', s[6:].strip() + '\x1f' + '\n'.join(buf))); i = j + 1; continue
        if s == ':::cols':
            # две колонки рядом: :::cols … :::col … ::: — там, где два случая расходятся
            j = i + 1; cols, buf = [], []
            while j < len(lines) and lines[j].strip() != ':::':
                if lines[j].strip() == ':::col':
                    cols.append('\n'.join(buf)); buf = []
                else:
                    buf.append(lines[j])
                j += 1
            cols.append('\n'.join(buf))
            blocks.append(('cols', '\x1e'.join(cols))); i = j + 1; continue
        if s.startswith('<details'):
            # спойлер: <details><summary>Ответ</summary> … </details> — ответ «Проверь себя» в учебнике
            j = i + 1; buf = []
            while j < len(lines) and lines[j].strip() != '</details>':
                buf.append(lines[j]); j += 1
            body = '\n'.join(buf)
            m = re.search(r'<summary>(.*?)</summary>', body, re.S)
            head = m.group(1).strip() if m else 'Ответ'
            body = re.sub(r'<summary>.*?</summary>', '', body, count=1, flags=re.S)
            blocks.append(('spoiler', head + '\x1f' + body)); i = j + 1; continue
        if s.startswith('```'):
            j = i + 1; buf = []
            while j < len(lines) and not lines[j].strip().startswith('```'):
                buf.append(lines[j]); j += 1
            # ```sys — система уравнений; ⟦…⟧ и ⟪…⟫ — буквы, написанные другой ручкой
            blocks.append(('sys' if s[3:].strip() == 'sys' else 'code', '\n'.join(buf))); i = j + 1; continue
        m = re.match(r'^(#{1,4}) (.+)$', s)
        if m:
            blocks.append(('h%d' % len(m.group(1)), m.group(2))); i += 1; continue
        if s.startswith('>'):
            buf = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                buf.append(re.sub(r'^>\s?', '', lines[i].strip())); i += 1
            blocks.append(('quote', '\n'.join(buf))); continue
        if s.startswith('|'):
            buf = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                buf.append(lines[i].strip()); i += 1
            blocks.append(('table', '\n'.join(buf))); continue
        if re.match(r'^([-*]|\d+\.) ', s):
            buf = []
            while i < len(lines):
                if re.match(r'^\s*([-*]|\d+\.) ', lines[i]) or (lines[i].startswith('  ') and lines[i].strip()):
                    buf.append(lines[i].rstrip()); i += 1; continue
                # пустая строка, за которой идёт отступ, — новый абзац того же пункта (формула под пунктом)
                if not lines[i].strip() and i + 1 < len(lines) and lines[i + 1].startswith('   ') \
                        and lines[i + 1].strip():
                    buf.append(''); i += 1; continue
                break
            blocks.append(('list', '\n'.join(buf))); continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(
                r'^\s*(#|>|\||```|---|[-*] |\d+\. )', lines[i].strip()):
            buf.append(lines[i].strip()); i += 1
        blocks.append(('p', ' '.join(buf)))
    return fold_task_lists(blocks)

TASK_HEAD = re.compile(r'^\*\*(Условие|Задача)[.:]')

def task_question(q):
    """Вопрос постановки: абзац или «Вопросы:» + список вопросов."""
    if not q:
        return ''
    out = ''
    # вторая часть данных («Она вешает так, чтобы:» + список) и вопрос — отдельные абзацы через \n\n
    for part in q.split('\n\n'):
        if '\n' in part:
            head, lst = part.split('\n', 1)
            out += f'<p>{inline(head)}</p>' + render_list(lst)
        else:
            out += f'<p>{inline(part)}</p>'
    return out


def fold_task_lists(blocks):
    """Список условий — внутрь рамки постановки (правило 13).

    «…так, чтобы выполнялись все условия:» + список + вопрос — это одна постановка.
    Без склейки список и вопрос падают под рамку, и блок кончается не вопросом.
    Склеенный абзац хранит части через \\n (список) и \\n\\n (вопрос): обычный
    абзац переводов строк не содержит, так что спутать не с чем.
    """
    out, i = [], 0
    while i < len(blocks):
        k, v = blocks[i]
        if (k == 'p' and TASK_HEAD.match(v) and v.rstrip().endswith(':')
                and i + 1 < len(blocks) and blocks[i + 1][0] == 'list'):
            v += '\n' + blocks[i + 1][1]; i += 2
            # ещё одна часть данных: «Беня считал так:» + список без вопросов
            while (i + 1 < len(blocks) and blocks[i][0] == 'p' and blocks[i][1].rstrip().endswith(':')
                    and not blocks[i][1].startswith('**') and blocks[i + 1][0] == 'list'
                    and '?' not in blocks[i + 1][1]):
                v += '\n\n' + blocks[i][1] + '\n' + blocks[i + 1][1]; i += 2
            if i < len(blocks) and blocks[i][0] == 'p' and '?' in blocks[i][1] \
                    and not blocks[i][1].startswith('**'):
                v += '\n\n' + blocks[i][1]; i += 1
            # вопросы списком: «Вопросы:» + список, где в пунктах стоит «?»
            elif (i + 1 < len(blocks) and blocks[i][0] == 'p' and blocks[i][1].rstrip().endswith(':')
                    and not blocks[i][1].startswith('**') and blocks[i + 1][0] == 'list'
                    and '?' in blocks[i + 1][1]):
                v += '\n\n' + blocks[i][1] + '\n' + blocks[i + 1][1]; i += 2
            out.append((k, v)); continue
        out.append(blocks[i]); i += 1
    return out

# ——————————————————————————— рендер ———————————————————————————

CARDS = [
    (r'^\*\*Типичная ошибка',            'wrong',  'Типичная ошибка'),
    (r'^\*\*Заметь главное',             'key',    'Заметь главное'),
    (r'^\*\*🎯 ?Боевой арсенал',         'arsenal','🎯 Боевой арсенал'),
    (r'^\*\*Идея\.',                     'idea',   'Идея'),
    (r'^\*\*Ритуал ',                    'ritual', None),
    (r'^\*\*Пример ',                    'exam',   None),
    (r'^\*\*Задача[.:]',                  'task',   'Задача'),
    (r'^\*\*Условие[.:]',                 'task',   'Условие'),
    (r'^\*\*Шаг \d',                     'step',   None),
    # заголовок раздела-операнда («**1. N(5 цифр).**», «**Сборка.**») крупнее формул под ним (родитель 2.11.2026)
    (r'^\*\*(\d+\. [^*\n]+|Сборка[^*\n]*)\*\*$', 'sec', None),
    # подраздел-субмир («**2.3. N(445566).**») — меньше раздела, крупнее формул
    (r'^\*\*\d+\.\d+\. [^*\n]+\*\*$', 'subsec', None),
]

# строка таблицы, подпись которой начинается с цветного значка, тонируется цветом
# самого предмета (бусины, фрукта): цвет обозначает предмет и ничего больше
ROW_TINT = {'🔴': 'red', '🟡': 'yellow', '🟢': 'green',
            '🍋': 'yellow', '🍊': 'orange', '🥭': 'red'}

def render_table(src):
    rows = [r for r in src.split('\n') if not re.match(r'^\|[\s:|-]+\|$', r)]
    # таблица с тонированными строками перерисовывается от шага к шагу —
    # столбцы держат одну ширину, чтобы это читалось как та же самая таблица
    tinted = any(r.strip('|').strip().startswith(tuple(ROW_TINT)) for r in rows[1:])
    out = ['<div class="tw"><table class="grow">' if tinted else '<div class="tw"><table>']
    for n, r in enumerate(rows):
        cells = [c.strip() for c in r.strip('|').split('|')]
        # клетка в ⟦…⟧ — выбранное значение (вход перебора); остальные клетки
        # из него следуют, поэтому вход красится отдельно
        inp = {i for i, c in enumerate(cells) if re.fullmatch(r'⟦.+⟧', c)}
        cells = [c[1:-1] if i in inp else c for i, c in enumerate(cells)]
        tag = 'th' if n == 0 else 'td'
        tint = next((c for m, c in ROW_TINT.items() if cells[0].startswith(m)), None)
        tr = f'<tr class="t-{tint}">' if tint and n else '<tr>'
        # клетка целиком жирная — новая на этом шаге таблицы
        cls = lambda c: ' class="new"' if n and re.fullmatch(r'\*\*[^*]+\*\*', c) else ''
        mark = lambda i, c: ' class="inp"' if i in inp else cls(c)
        out.append(tr + ''.join(f'<{tag}{mark(i, c)}>{inline(c)}</{tag}>'
                                for i, c in enumerate(cells)) + '</tr>')
    out.append('</table></div>')
    return '\n'.join(out)

TLDR_HEAD = re.compile(r'^\*\*⚡ ?Коротко')

def is_tldr(src):
    return bool(TLDR_HEAD.match(src.strip()))

def render_tldr(src, visuals=None, used=None):
    """Блок «⚡ Коротко» — конспект решения под условием.

    Карточки (Идея, Шаг) внутри не раскрываются: блок — сам по себе карточка,
    вложенная рамка в рамке только шумит. Иллюстрации ставятся по якорю внутрь
    блока — рисунок с буквами принадлежит конспекту, а не разбору под ним.

    Если у шагов есть итоги (строки «→ …»), конспект рисуется слоями: каждый шаг
    свёрнут в строку «название → итог», обоснование раскрывается по нажатию.
    Верхний слой — всё решение одним взглядом, нижний — почему каждый итог верен.
    """
    blocks = parse(src)
    layered = any(k == 'p' and v.startswith('→') for k, v in blocks)
    out, step = [], None          # step = [заголовок, итоги, тело]

    def figs(v):
        if visuals is None:
            return []
        key = re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', v)).strip()
        hit = []
        for anchor, figure in visuals.items():
            if anchor_hit(anchor, key) and anchor not in used:
                used.add(anchor)
                hit.append(figure)
        return hit

    def one(k, v):
        if k == 'p' and v.startswith('→'):
            # итог шага конспекта: несгораемый артефакт, видный глазом
            return f'<p class="res st">{inline(v)}</p>'
        if k == 'p' and re.fullmatch(r'\*[^*].*[^*]\*', v.strip()):
            # подпись-источник над уравнением: откуда в условии оно взято
            return f'<p class="src st">{inline(v)}</p>'
        if k == 'p' and not is_formula(v):
            return f'<p class="st">{inline(v)}</p>'
        return render_block((k, v))

    def close():
        if step:
            head, res, body = step
            out.append('<details class="stp"><summary><span class="tl-h">' + inline(head) + '</span>'
                       + ''.join(f'<span class="tl-r">{inline(r)}</span>' for r in res)
                       + '</summary><div class="tl-b">' + '\n'.join(body) + '</div></details>')

    for k, v in blocks:
        if k == 'p' and TLDR_HEAD.match(v):
            out.append('<span class="tag">⚡ Коротко</span>')
            if layered:
                out.append('<button class="openall" type="button" onclick="var d=this.closest(\'.tldr\')'
                           '.querySelectorAll(\'details\'),o=![].every.call(d,function(x){return x.open});'
                           '[].forEach.call(d,function(x){x.open=o})">раскрыть / свернуть все шаги</button>')
            continue
        m = re.match(r'^(\*\*\d+\. [^*]+\*\*)\s*(.*)$', v) if layered and k == 'p' else None
        if layered and k == 'p' and re.match(r'^\*\*(Ответ|⚠)', v):
            close(); step = None
        if m:
            close()
            step = [m.group(1), [], []]
            if m.group(2):
                step[2].append(f'<p class="st">{inline(m.group(2))}</p>')
            step[2] += figs(v)
            continue
        if step is not None:
            if k == 'p' and v.startswith('→'):
                step[1].append(v[1:].strip())     # копия в заголовок шага
            step[2].append(one(k, v))
            step[2] += figs(v)
            continue
        out.append(one(k, v))
        out += figs(v)
    close()
    return '<div class="tldr st">' + '\n'.join(out) + '</div>'

def render_quote(src):
    if is_tldr(src):
        return render_tldr(src)
    cls = 'plan' if '✅' in src else 'res' if src.lstrip().startswith('◆') else 'note'
    if cls == 'plan':   # ✅ — только метка для конвертера; на странице артефакт выделен рамкой, галка не рисуется
        src = re.sub(r'✅\s*', '', src)
    if cls == 'res':    # ◆ — промежуточный итог (полученное ограничение): подсветка, отдельная от рассуждения (родитель 3.11.2026)
        src = re.sub(r'^\s*◆\s*', '', src)
    inner = []
    for blk in parse(src):
        inner.append(render_block(blk))
    return f'<div class="{cls} st">' + '\n'.join(inner) + '</div>'

def render_list(src):
    items, nums, cur = [], [], None
    for ln in src.split('\n'):
        m = re.match(r'^\s*([-*]|\d+\.) (.*)$', ln)
        if m:
            if cur is not None: items.append(cur)
            cur = m.group(2); nums.append(m.group(1))
        elif cur is not None:
            cur += '\n\n' if not ln.strip() else ('' if cur.endswith('\n\n') else ' ') + ln.strip()
    if cur is not None: items.append(cur)
    items = [render_item(x) for x in items]
    if re.match(r'^\s*\d+\.', src):
        # номер — из исходника: пункт с формулой на отдельной строке рвёт список на куски,
        # и счёт с единицы в каждом куске давал «1. 1. 1.»
        li = ''.join(f'<li><span class="lin">{num}</span> {x}</li>'
                     for num, x in zip(nums, items))
        return f'<ol class="st num">{li}</ol>'
    return '<ul class="st">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'

def render_item(x):
    """Пункт списка: первый абзац строкой, следующие — своими абзацами внутри пункта."""
    head, *rest = x.split('\n\n')
    return inline(head) + ''.join(f'<span class="lip">{inline(r)}</span>' for r in rest)

def render_inner(md, visuals=None, used=None):
    parts = []
    for k2, v2 in parse(md):
        if visuals is not None and k2 in ('cols', 'box', 'spoiler'):
            # вложенный блок сам ставит свои иллюстрации внутрь себя
            parts.append({'cols': render_cols, 'box': render_box, 'spoiler': render_spoiler}[k2](v2, visuals, used))
            continue
        parts.append(render_block((k2, v2)))
        if visuals is not None:
            key = re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', v2)).strip()
            for anchor, figure in visuals.items():
                if anchor_hit(anchor, key) and anchor not in used:
                    used.add(anchor); parts.append(figure)
    return ''.join(parts)

def anchor_hit(anchor, key):
    """Якорь рисунка — подстрока текста блока. «=…» — весь текст блока целиком: так ставится рисунок к блоку,
    чей текст сплошь входит в более ранний блок (ASCII-сетка из одних точек)."""
    return key == anchor[1:].strip() if anchor.startswith('=') else anchor in key

def render_box(v, visuals=None, used=None):
    tag, body = v.split('\x1f', 1)
    if tag.startswith('Приём: '):
        cls = 'priem split' if 'Цель приёма:' in body else 'priem'   # split: приём дал формулу из операндов — разделы-операнды ниже красятся цветом рамки
        return (f'<div class="card {cls} st"><span class="tag">Приём</span><p class="hook">{inline(tag[7:])}</p>'
                f'{render_inner(body, visuals, used)}</div>')
    return (f'<div class="card box st"><span class="tag">{inline(tag)}</span>'
            f'{render_inner(body, visuals, used)}</div>')

def render_spoiler(v, visuals=None, used=None):
    """Свёрнутый блок: иллюстрации решения встают внутрь него, а не под ним (иначе рисунок выдаёт решение)."""
    head, body = v.split('\x1f', 1)
    return (f'<details class="card spoiler st"><summary>{inline(head)}</summary>'
            f'{render_inner(body, visuals, used)}</details>')

def render_cols(v, visuals=None, used=None):
    out = []
    for col in v.split('\x1e'):
        parts = []
        for k2, v2 in parse(col):
            parts.append(render_block((k2, v2)))
            if visuals is not None:
                key = re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', v2)).strip()
                for anchor, figure in visuals.items():
                    if anchor_hit(anchor, key) and anchor not in used:
                        used.add(anchor); parts.append(figure)
        out.append(f'<div class="col">{"".join(parts)}</div>')
    return f'<div class="cols2">{"".join(out)}</div>'

def render_block(b):
    k, v = b
    if k == 'hr':   return '<hr>'
    if k == 'cols':
        return render_cols(v)
    if k == 'box':
        return render_box(v)
    if k == 'spoiler':
        head, body = v.split('\x1f', 1)
        inner = ''.join(render_block(b) for b in parse(body))
        return f'<details class="card spoiler st"><summary>{inline(head)}</summary>{inner}</details>'
    if k == 'code': return f'<pre class="ascii st">{html.escape(v)}</pre>'
    if k == 'sys':  return f'<pre class="sys st">{pens(subs(html.escape(v)))}</pre>'
    if k == 'table':return f'<div class="st">{render_table(v)}</div>'
    if k == 'quote':return render_quote(v)
    if k == 'list': return render_list(v)
    if k.startswith('h'):
        n = int(k[1])
        return f'<h{n} class="st">{inline(v)}</h{n}>'
    if '\n' in v and TASK_HEAD.match(v):     # постановка со списком условий
        head, rest = v.split('\n', 1)
        lst, _, q = rest.partition('\n\n')
        body = inline(head)
        m = re.match(r'^<b>(.+?)</b>\s*', body)
        tag, body = m.group(1).rstrip(':.'), body[m.end():]
        return (f'<div class="card task st"><span class="tag">{tag}</span><p>{body}</p>'
                + render_list(lst) + task_question(q) + '</div>')
    f = is_formula(v)
    if f:
        # ⇒ разделяет мысли, = и + внутри них: вокруг ⇒ шире пробел, чем вокруг знаков (родитель 2.11.2026)
        body = re.sub(r' ?⇒ ?', '<span class="imp">⇒</span>', inline(f))
        return f'<div class="frm st">{body}</div>'
    for pat, cls, tag in CARDS:
        if re.match(pat, v):
            body = inline(v)
            if tag:
                m = re.match(r'^<b>(.+?)</b>\s*', body)
                if m:
                    tag, body = m.group(1).rstrip(':.'), body[m.end():]
                return (f'<div class="card {cls} st"><span class="tag">{tag}</span>'
                        f'<p>{body}</p></div>')
            return f'<p class="{cls} st">{body}</p>'
    return f'<p class="st">{inline(v)}</p>'

def first_sentence(t, limit=150):
    t = re.sub(r'^\*\*[^*]+\*\*[:\s]*', '', t)
    t = re.sub(r'\*\*|\*|`', '', t)
    m = re.search(r'^(.+?[.!?])(\s|$)', t)
    r = m.group(1) if m else t
    return r if len(r) <= limit else r[:limit].rsplit(' ', 1)[0] + '…'


TRANS = {'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'e','ж':'zh','з':'z','и':'i',
         'й':'y','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t',
         'у':'u','ф':'f','х':'h','ц':'c','ч':'ch','ш':'sh','щ':'sch','ъ':'','ы':'y','ь':'',
         'э':'e','ю':'yu','я':'ya'}

def slug(t):
    t = t.lower().replace('ё', 'е')
    out = ''.join(TRANS.get(c, c if c.isalnum() else '-') for c in t)
    return re.sub(r'-+', '-', out).strip('-')[:48]


BATTLE_H = re.compile(r'^\s*✍')
# Чем ✍-блок кончается. Заголовка у следующего разбора нет — он набран жирными
# абзацами, и без этого списка «боевой записью» становился весь разбор следующей
# задачи: 88 из 300 пунктов колонки решебника, включая её ответ.
BATTLE_END = re.compile(r'^\*\*(Шаг |Разобранный пример|Пример |Разбор|Ход |\d+\.\d+ — )')
BATTLE_H4 = re.compile(r'^\s*(Запись|💬)')


def doc_kind(src_path):
    """Учебник или документ с решениями. От вида зависит вся левая колонка.

    У учебника в колонке сухой остаток главы — то, что из неё уносят: идея,
    формула, ритуал, наблюдение. У документа с решениями уносить нечего:
    там нет ни идей, ни ритуалов, есть разборы, и остаток вырождается.
    Полезна там боевая запись — план и то, что ребёнок пишет на туре.
    """
    name = os.path.basename(src_path or '')
    if '_idealnye' in name:
        return 'idealnye'   # идеальные решения образцов: одна колонка, без остатка и без боевой записи
    if '_paket_' in name:
        return 'single'     # пакеты этапа Г: сплошная страница без левой колонки (решение родителя 3.11.2026)
    if '_kombinatorika_' in name:
        return 'single'     # учебник комбинаторики: одна колонка, без сухого остатка (решение родителя 24.10.2026)
    if name.startswith(('math5_', 'math6_', 'math7_')) and '_uchebnik' in name:
        return 'single'     # школьные учебники 5–7 класса: одна колонка, как учебник комбинаторики (решение родителя 25.10.2026)
    if '_uchebnik' in name:
        return 'uchebnik'
    if re.search(r'_(resheniya|reshebnik|klyuch|podskazki)', name):
        return 'resheniya'
    return 'uchebnik'   # родительские документы идут учебниковой веткой: у неё свой фолбэк


def battle_artifact(k, v, want_phrase):
    """Что из ✍-блока попадает в колонку: план, фраза, строки записи.

    Дословно и в порядке появления. Проза ✍-блока (курсивная шапка, легенда,
    словесная проверка) не идёт — в колонке нужна запись, а не текст о ней.
    Точка в конце строки здесь формуле не мешает: боевая запись кончается
    предложением-итогом («Ответ = 13 + 21 + 21 + 13 = 68.»), и терять его нельзя.
    """
    if k == 'quote' and '✅' in v:
        clean = re.sub(r'[*`>#]', '', v)
        m = re.search(r'Ответ[^=\n]{0,24}=\s*[^\n]+', clean)
        if m:
            return ('План', m.group(0).strip())
        # план без строки «Ответ = …»: у периметров он и есть набор формул
        out = [('План', f) for f in
               (is_formula(ln.strip()) for ln in clean.split('\n')) if f]
        return out or None
    if k == 'list':
        out = []
        for ln in v.split('\n'):
            ln = re.sub(r'^\s*(?:[-*]|\d+\.)\s+', '', ln).strip()
            if ln:
                out.append(('На туре', ln))
        return out
    if k != 'p':
        return None
    if want_phrase:
        m = re.fullmatch(r'\*\*(.+)\*\*', v.strip())
        if m:
            return (want_phrase, m.group(1).strip())
    f = is_formula(v) or is_formula(re.sub(r'\.(\*{0,2})$', r'\1', v.strip()))
    if f:
        return ('На туре', f)
    # Итог записи бывает без знака отношения: «а) 97 цифр», «Нельзя.»,
    # «{1, 2, 7, 8} и {3, 4, 5, 6}». Внутри ✍-блока жирная строка — это запись
    # по определению, и терять из-за is_formula именно ответ нельзя.
    m = re.fullmatch(r'\*\*(.+?)\*\*\.?', v.strip())
    if m and len(m.group(1)) <= 90:
        return ('На туре', m.group(1).strip())
    # легенда обозначений открывает запись, но записью не является
    if re.match(r'^(Кирпичики|Обозначения)\s*:', v.strip()):
        return ('Кирпичики', first_sentence(v))
    return None


def battle_spec(blocks):
    """Боевая запись главы: содержимое её ✍-блоков, в порядке появления.

    Фраза-объяснение идёт в колонку **обеими строками** — испанской и русским
    переводом под ней: на бумагу выносится испанская, но читать колонку ребёнок
    должен без перевода в уме. Пара склеивается в один пункт, а не в два.
    """
    spec, seen = [], set()
    in_battle, want_phrase, pending = False, '', None

    def add(idx, art):
        # дедуп только против соседа: одна и та же фраза законно стоит
        # у двух задач одного блока, и выбрасывать второй показ нельзя
        if art and (not spec or spec[-1][1][1] != art[1]):
            spec.append((idx, art))

    def flush():
        nonlocal pending
        if pending:
            add(pending[0], (pending[1], pending[2]))
            pending = None

    for idx, (k, v) in enumerate(blocks):
        if k in ('h1', 'h2', 'h3'):
            flush()
            in_battle, want_phrase = bool(BATTLE_H.match(v)), ''
            continue
        if k == 'h4':
            flush()
            want_phrase = ''
            if in_battle and not BATTLE_H4.match(v):
                in_battle = False      # чужой подзаголовок — ✍-блок кончился
            elif in_battle and '💬' in v:
                want_phrase = '💬 Полнота' if 'конц' in v.lower() else '💬 Фраза'
            continue
        if in_battle and k == 'p' and BATTLE_END.match(v.strip()):
            flush()
            in_battle, want_phrase = False, ''
            continue
        if not in_battle:
            continue
        if want_phrase and k == 'p':
            s = v.strip()
            m = re.fullmatch(r'\*\*(.+)\*\*', s)
            if m and pending is None:
                pending = (idx, want_phrase, m.group(1).strip())
                continue
            m = re.fullmatch(r'\*(.+)\*', s)
            if pending and m:
                add(pending[0], (pending[1], pending[2] + '\n*' + m.group(1).strip() + '*'))
                pending, want_phrase = None, ''
                continue
            flush()
            want_phrase = ''
        got = battle_artifact(k, v, '')
        for a in (got if isinstance(got, list) else [got]):
            add(idx, a)
    flush()
    return spec


def dry_spec(blocks):
    """Сухой остаток главы — то, что из неё уносят. Ветка учебника."""
    spec, seen, in_ex, in_battle = [], set(), False, False
    for idx, (k, v) in enumerate(blocks):
        if k in ('h1', 'h2', 'h3'):
            in_battle = bool(BATTLE_H.match(v))
            continue
        # ✍-блок обязан кончиться там же, где он кончается в боевой ветке:
        # своего заголовка у следующего разбора нет, он набран жирным абзацем.
        # Без этого всё, что стоит в главе ПОСЛЕ первого ✍-блока (наблюдения и
        # планы следующих примеров), молча выпадало из сухого остатка.
        if in_battle and k == 'h4' and not BATTLE_H4.match(v):
            in_battle = False
        if in_battle and k == 'p' and BATTLE_END.match(v.strip()):
            in_battle = False
        if in_battle:
            continue          # ✍-блок разобранного примера в сухой остаток не идёт
        if k == 'p' and re.match(r'^\*\*(Разобранный пример|Пример|Разбор|Шаг \d)', v):
            in_ex = True
        a = artifact(k, v, in_ex)
        if a and a[1] not in seen:
            seen.add(a[1])
            spec.append((idx, a))
    return spec


def chapter_artifacts(blocks, kind):
    """Левая колонка главы — список (индекс блока, (ярлык, текст)).

    У учебника это всегда сухой остаток: ✍-блоки разобранных примеров в него
    не попадают, колонка остаётся ровно той же, что была до их появления.
    У документа с решениями колонка — боевая запись; если в главе ✍-блоков нет
    (вводные разделы «Условия — коротко», «Порядок решения на туре»),
    работает тот же сухой остаток.

    Второй элемент — сработала ли боевая ветка. От него зависит шапка колонки:
    обещать «Что пишешь на туре» над списком разделов нельзя.
    """
    if kind == 'uchebnik':
        return dry_spec(blocks), False
    b = battle_spec(blocks)
    return (b, True) if b else (dry_spec(blocks), False)


def artifact(k, v, in_example=False):
    """Что из блока попадает в сухой остаток. Только дословный текст MD.

    Из разобранных примеров в остаток идут план и наблюдение, но не промежуточная
    арифметика: формулы берём лишь из теоретической части главы.
    """
    if k == 'quote' and '✅' in v:
        clean = re.sub(r'[*`>#]', '', v)
        m = re.search(r'Ответ[^=\n]{0,24}=\s*[^\n]+', clean)
        if m:
            return ('План', m.group(0).strip())
        clean = re.sub(r'✅|План готов[.:]?', '', clean)
        return ('План', first_sentence(clean.strip()))
    if k != 'p':
        return None
    f = is_formula(v)
    if f:
        return None if in_example else ('Формула', f)
    if v.startswith('**Идея.**'):
        return ('Идея', first_sentence(v))
    if v.startswith('**Заметь главное'):
        return ('Заметь главное', first_sentence(v))
    if v.startswith('**Обозначения'):
        return ('Обозначения', first_sentence(v))
    m = re.match(r'^\*\*(Подсказка \d+)', v)
    if m:
        return (m.group(1), first_sentence(v))
    m = re.match(r'^\*\*(Ритуал [^*—-]+)', v)
    if m:
        return (m.group(1).strip(' .—-'), first_sentence(v))
    m = re.match(r'^\*\*(Типичная ошибка №\d+)', v)
    if m:
        return (m.group(1), first_sentence(v))
    return None


def split_chapters(md):
    """[(титул документа, подзаголовок), [(часть, заголовок главы, блоки)]]"""
    blocks = parse(md)
    head = []
    while blocks and blocks[0][0] in ('h1', 'h2', 'h3'):
        head.append(blocks.pop(0)[1])
    title = head[0] if head else 'Учебник'
    sub = ' · '.join(head[1:])
    chapters, part, cur, pre = [], '', None, []
    for k, v in blocks:
        if k in ('h1', 'h2'):
            part = v if k == 'h1' else part
            cur = {'title': v, 'part': part if k == 'h2' else '',
                   'ispart': k == 'h1', 'blocks': []}
            chapters.append(cur)
            continue
        if cur is None:
            pre.append((k, v))
            continue
        cur['blocks'].append((k, v))
    return title, sub, [c for c in chapters if c['blocks']], pre


def xlink_html(x):
    if not x:
        return ''
    lbl, href, title = x
    arrow = '←' if lbl.startswith(('Теория', 'Задачи блока')) else '→'
    return (f'<p class="xlink"><a href="{href}">{arrow} {html.escape(lbl)}: '
            f'<b>{html.escape(plain(title))}</b></a></p>')


def val_html(lbl, val):
    """Формулы в сухом остатке переносятся по знаку равенства."""
    h = inline(val).replace('\n', '<br>')
    # перенос по «=» — только когда строка длиннее строки колонки, и один раз:
    # иначе «KL = 27» занимало две строки и колонка выглядела столбиком сирот
    if lbl == 'Формула' and ',' not in val and len(val) > 46:
        h = re.sub(r'\s+=\s+', '<br>= ', h, count=1)
    return h


def page_names(chapters):
    return ['%02d-%s.html' % (n + 1, slug(c['title'])) for n, c in enumerate(chapters)]


def counterpart(src_path):
    """Учебник ↔ решебник: файл-напарник рядом, если он есть."""
    if not src_path:
        return None
    for a, b in (('_uchebnik.md', '_reshebnik.md'), ('_reshebnik.md', '_uchebnik.md')):
        if src_path.endswith(a):
            cand = src_path[:-len(a)] + b
            if os.path.exists(cand):
                return cand
    return None


def crosslinks(src_path, chapters, names):
    """Связка «глава ↔ её блок задач» по явной пометке «(глава N)» в решебнике.

    Номер берётся из самого заголовка, а не из порядка глав: переставят главы —
    ссылка либо останется верной, либо не построится, но не соврёт.
    """
    other = counterpart(src_path)
    if not other:
        return {}
    _, _, ochaps, _ = split_chapters(open(other).read())
    onames = page_names(ochaps)
    odir = os.path.basename(other)[:-3]
    # напарник не собран в HTML (решебники 5–6 класса) — ссылка вела бы в никуда
    if not os.path.isdir(os.path.join(os.path.dirname(src_path), odir)):
        return {}
    by_chapter, by_block = {}, {}
    for oc, on in zip(ochaps, onames):
        m = re.match(r'^Глава (\d+)', oc['title'])
        if m:
            by_chapter[m.group(1)] = (on, oc['title'])
        m = re.search(r'\(глава (\d+)\)', oc['title'])
        if m:
            by_block[m.group(1)] = (on, oc['title'])
    out = {}
    for n, c in enumerate(chapters):
        m = re.match(r'^Глава (\d+)', c['title'])
        if m and m.group(1) in by_block:
            f, t = by_block[m.group(1)]
            out.setdefault(n, []).append(
                ('Задачи к этой главе', f'../{odir}/{f}', re.sub(r'\s*\(глава \d+\)', '', t)))
            continue
        m = re.search(r'\(глава (\d+)\)', c['title'])
        if m and m.group(1) in by_chapter:
            f, t = by_chapter[m.group(1)]
            out.setdefault(n, []).append(('Теория к этому блоку', f'../{odir}/{f}', t))
    return out


def razbor_links(src_path, chapters):
    """Решебник → отдельный файл разборов: блок N ведёт к первому разбору N.x."""
    if not src_path or not src_path.endswith('_reshebnik.md'):
        return {}
    other = src_path[:-len('_reshebnik.md')] + '_resheniya.md'
    if not os.path.exists(other):
        return {}
    _, _, ochaps, _ = split_chapters(open(other).read())
    onames = page_names(ochaps)
    odir = os.path.basename(other)[:-3]
    first = {}
    for oc, on in zip(ochaps, onames):
        m = re.match(r'^(\d+)\.\d+', oc['title'])
        if m:
            first.setdefault(m.group(1), (on, oc['title']))
    out = {}
    for n, c in enumerate(chapters):
        m = re.match(r'^Блок (\d+)', c['title'])
        if m and m.group(1) in first:
            f, t = first[m.group(1)]
            out[n] = ('Разборы по шагам', f'../{odir}/{f}', t)
    return out


def answer_links(chapters, names):
    """Внутри решебника: блок задач ↔ его «ответы и боевые записи».

    Ключ — заголовочный префикс («Блок 3», «Бонус-блок»), а не порядок глав:
    ответы лежат отдельной пачкой в конце документа и нумерации не повторяют.
    """
    prob, ans = {}, {}
    for n, c in enumerate(chapters):
        m = re.match(r'^(Блок \d+|Бонус-блок)\s*[—–-]\s*(.*)$', plain(c['title']))
        if m:
            (ans if m.group(2).lower().startswith('ответы') else prob)[m.group(1)] = n
    out = {}
    for k, pn in prob.items():
        an = ans.get(k)
        if an is None:
            continue
        out.setdefault(pn, []).append(
            ('Ответы и боевые записи', names[an], plain(chapters[an]['title'])))
        out.setdefault(an, []).append(
            ('Задачи блока', names[pn],
             re.sub(r'\s*\((?:глава \d+|дополнение [^)]*)\)', '',
                    plain(chapters[pn]['title']))))
    return out


def build_pages(md, visuals=None, src_path=None):
    global STACK_FRACTIONS
    visuals = visuals or {}
    kind = doc_kind(src_path)
    STACK_FRACTIONS = os.path.basename(src_path or '').startswith(('math5_', 'math6_', 'math7_'))
    page_tpl = TEMPLATE.replace('</style>', FRAC_CSS + '</style>', 1) if STACK_FRACTIONS else TEMPLATE
    title, sub, chapters, pre = split_chapters(md)
    files, used, shown_part = {}, set(), None
    names = page_names(chapters)
    xmap = crosslinks(src_path, chapters, names)
    for n, lk in razbor_links(src_path, chapters).items():
        xmap.setdefault(n, []).append(lk)
    for n, lks in answer_links(chapters, names).items():
        xmap.setdefault(n, []).extend(lks)

    for n, c in enumerate(chapters):
        # 1) какие блоки главы дают левую колонку
        spec, is_battle = chapter_artifacts(c['blocks'], kind)
        if not spec:      # родительские документы: остаток из подзаголовков
            # ✍-блок и его подзаголовки сюда не попадают: в учебниковой колонке
            # боевой записи не место, а глава без остатка иначе показывала бы
            # ярлык «Раздел ✍ Что достаточно написать на туре»
            spec = [(idx, ('Раздел', re.sub(r'\*\*|\*|`', '', v)))
                    for idx, (k, v) in enumerate(c['blocks'])
                    if k in ('h3', 'h4') and not BATTLE_H.match(v)
                    and '💬' not in v and 'Запись' != v.strip()]
        at = {idx: n for n, (idx, _) in enumerate(spec)}
        arts = [a for _, a in spec]

        # 2) одна сборка тела: разметка + якоря артефактов + иллюстрации
        body = []
        for idx, (k, v) in enumerate(c['blocks']):
            if k == 'quote' and is_tldr(v):
                body.append(render_tldr(v, visuals, used))
                continue
            if k == 'cols':
                body.append(render_cols(v, visuals, used))
                continue
            if k == 'box':
                body.append(render_box(v, visuals, used))
                continue
            if k == 'spoiler':
                body.append(render_spoiler(v, visuals, used))
                continue
            h = render_block((k, v))
            if idx in at:
                h = f'<div id="a{at[idx]}" data-art="{at[idx]}">{h}</div>'
            key = re.sub(r'\s+', ' ', re.sub(r'[*`>#|]', '', v)).strip()
            figs = []
            for anchor, figure in visuals.items():
                if anchor_hit(anchor, key) and anchor not in used:
                    used.add(anchor)
                    figs.append(figure)
            if figs and k == 'code' and any('class="zamena' in f or 'zamena"' in f for f in figs):
                # ASCII-рисунок заменён SVG (CLAUDE.md, правило 8: «ASCII boards … become SVG»):
                # рисунок встаёт на место блока, исходник остаётся в разметке скрытым — сверка текста его видит
                body.extend(figs)
                body.append(h.replace('<pre class="ascii st">', '<pre class="ascii st zam" hidden>', 1))
            elif figs and k == 'p' and TASK_HEAD.match(v):
                # рисунок условия встаёт справа от рамки постановки, а не под ней
                body.append(f'<div class="taskfig">{h}<div class="tf-fig">{"".join(figs)}</div></div>')
            else:
                body.append(h)
                body.extend(figs)

        # ярлык печатается только когда он сменился: подряд идущие строки боевой
        # записи — одна группа, и семь раз «На туре» ничего не сообщают
        btns, prev = [], None
        for i, (lbl, val) in enumerate(arts):
            # схлопывание ярлыка — только в боевой колонке; учебниковый
            # сухой остаток остаётся ровно таким, каким был
            cont = (is_battle and lbl == prev
                    and (lbl == 'На туре' or lbl.startswith('💬')))
            head = '' if cont else f'<span class="lbl">{html.escape(lbl)}</span>'
            mono = ' f' if (lbl in ('Формула', 'На туре')
                            or (is_battle and lbl == 'План')) else ''
            if lbl.startswith('💬'):
                mono = ' ph'          # испанская фраза с переводом — свой кегль
            btns.append(f'<button class="art{" cont" if cont else ""}" data-art="{i}">'
                        f'{head}<span class="val{mono}">{val_html(lbl, val)}</span></button>')
            prev = lbl
        nav = '\n'.join(btns) or \
            '<p class="flab">В этом разделе выносить в остаток нечего.</p>'

        prev = f'<a href="{names[n-1]}">← {html.escape(plain(chapters[n-1]["title"]))}</a>' if n else ''
        nxt = f'<a href="{names[n+1]}">{html.escape(plain(chapters[n+1]["title"]))} →</a>' if n < len(chapters) - 1 else ''
        chapnav = (f'<a href="index.html">все главы</a> · {n+1} из {len(chapters)}')
        partlab = f'<p class="chapnav">{chapnav}</p>' if kind == 'single' and len(chapters) > 1 else ''
        if c.get('ispart'):
            shown_part = c['title']   # заголовок части уже стоит титулом страницы
        if c['part'] and c['part'] != shown_part:
            partlab += f'<p class="partlab">{inline(c["part"])}</p>'
            shown_part = c['part']

        files[names[n]] = (page_tpl
            .replace('{{TITLE}}', inline(c['title']))
            .replace('{{TITLE_TXT}}', html.escape(plain(c['title'])))
            .replace('{{DOC}}', inline(title))
            .replace('{{PARTLAB}}', partlab)
            .replace('{{SUB}}', '')
            .replace('{{CHAPNAV}}', chapnav)
            .replace('{{RTITLE_TAG}}', '' if (not spec or kind in ('idealnye', 'single')) else
                     '<p class="rtitle">%s</p>' %
                     ('Что пишешь на туре' if is_battle else 'Сухой остаток главы'))
            # ширину задаёт факт боевой записи, а не имя файла: у вводных
            # разделов документа-решения колонка обычная, и растягивать её незачем
            .replace('{{WRAPCLASS}}', ' single' if kind in ('idealnye', 'single') else ' battle' if is_battle else '')
            .replace('{{NAV}}', '' if kind in ('idealnye', 'single') else nav)
            .replace('{{BODY}}', '\n'.join(body))
            .replace('{{FOOT}}', ''.join(xlink_html(x) for x in xmap.get(n, [])) +
                     f'<div class="pager">{prev}{nxt}</div>'))

    rows = []
    lastpart = None
    for n, c in enumerate(chapters):
        if c['part'] != lastpart and c['part']:
            rows.append(f'<div class="navpart">{html.escape(plain(c["part"]))}</div>')
            lastpart = c['part']
        idea = next((artifact(k, v)[1] for k, v in c['blocks']
                     if artifact(k, v) and artifact(k, v)[0] == 'Идея'), '')
        rows.append(f'<a class="ix" href="{names[n]}"><b>{html.escape(plain(c["title"]))}</b>'
                    f'<span>{html.escape(idea)}</span></a>')
    files['index.html'] = (INDEX
        .replace('{{TITLE}}', inline(title))
        .replace('{{TITLE_TXT}}', html.escape(plain(title)))
        .replace('{{RTITLE_TAG}}', '').replace('{{WRAPCLASS}}', '')
        .replace('{{SUB}}', inline(sub))
        .replace('{{PRE}}', '\n'.join(render_block(b) for b in pre))
        .replace('{{ROWS}}', '\n'.join(rows)))

    missed = [a for a in visuals if a not in used]
    if missed:
        print('⚠ иллюстрации без якоря в тексте:', missed, file=sys.stderr)
    return files


# ——————————————————————————— сверка переноса ———————————————————————————

def visible_text(h):
    h = re.sub(r'<style.*?</style>|<script.*?</script>|<aside.*?</aside>', ' ', h, flags=re.S)
    h = re.sub(r'<[^>]+>', ' ', h)
    return html.unescape(h)

def norm(s):
    s = unicodedata.normalize('NFKC', s)
    s = re.sub(r'[*`_>#|\[\]]', '', s)
    s = s.replace('—', '-').replace('–', '-').replace('−', '-')
    s = re.sub(r'[«»"“”]', '', s)
    return re.sub(r'\s+', ' ', s).strip().lower()

def sentences(t):
    t = re.sub(r'\s+', ' ', t)
    return [x.strip() for x in re.split(r'(?<=[.!?:;])\s+', t) if len(x.strip()) > 25]

def md_text(md, drop_head=False, drop_h2=False):
    """Плоский текст MD — ровно те слова, которые обязаны доехать до HTML."""
    out = []
    blocks = parse(md)
    if drop_head:
        while blocks and blocks[0][0] in ('h1', 'h2', 'h3'):
            blocks.pop(0)
    for k, v in blocks:
        if k == 'hr' or (drop_h2 and k in ('h1', 'h2')):
            continue
        if k == 'table':
            for r in v.split('\n'):
                if re.match(r'^\|[\s:|-]+\|$', r):
                    continue
                out.append(' '.join(c.strip() for c in r.strip('|').split('|')))
        elif k == 'quote':
            out.append(md_text(v))
        elif k == 'cols':
            out.extend(md_text(c) for c in v.split('\x1e'))
        elif k == 'box':
            t_, b_ = v.split('\x1f', 1)
            out.extend([t_, md_text(b_)])
        elif k == 'spoiler':
            t_, b_ = v.split('\x1f', 1)
            out.extend([t_, md_text(b_)])
        else:
            out.append(v)
    # адрес ссылки [текст](файл.html) на странице не виден — в сверку идёт только текст ссылки
    return re.sub(r'\]\([^)\s]+\.html(?:#[^)\s]*)?\)', ']', ' '.join(out))

WORD = re.compile(r"[0-9a-zA-Zа-яёА-ЯЁ]+", re.U)

def words(t):
    t = re.sub('[' + ''.join(VULGAR) + ']', lambda v: ' ' + VULGAR[v.group(0)], t)
    t = unicodedata.normalize('NFKC', t)
    return WORD.findall(t.lower())

def js_ok(html_path):
    """Синтаксис скрипта страницы: сломанный JS гасит всё проявление."""
    import subprocess, tempfile, shutil
    src = open(html_path).read()
    m = re.search(r'<script>(.*?)</script>', src, re.S)
    if not m:
        return 'скрипта нет'
    if not shutil.which('node'):
        return 'node недоступен — не проверен'
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as f:
        f.write(m.group(1)); tmp = f.name
    r = subprocess.run(['node', '--check', tmp], capture_output=True, text=True)
    return 'ок' if r.returncode == 0 else 'СЛОМАН: ' + r.stderr.strip().split(chr(10))[0]


def check(md_path, html_path, minrun=3):
    import difflib
    import glob, os
    if os.path.isdir(html_path):
        parts = sorted(f for f in glob.glob(os.path.join(html_path, '*.html'))
                       if not f.endswith('index.html'))
        idx = open(os.path.join(html_path, 'index.html')).read()
        m = re.search(r'<div class="pre">(.*?)</div>\s*<div class="navpart"|'
                      r'<div class="pre">(.*?)</div>\s*<a class="ix"', idx, re.S)
        pre = (m.group(1) or m.group(2)) if m else ''
        raw = pre + '\n' + '\n'.join(open(f).read() for f in parts)
    else:
        parts = [html_path]
        raw = open(html_path).read()
    nfig = len(re.findall(r'<figure', raw))
    raw = re.sub(r'<figure.*?</figure>|<title>.*?</title>', ' ', raw, flags=re.S)
    raw = re.sub(r'<p class="sub">.*?</p>', ' ', raw, flags=re.S)
    raw = re.sub(r'<div class="pager">.*?</div>', ' ', raw, flags=re.S)
    raw = re.sub(r'<p class="chapnav">.*?</p>', ' ', raw, flags=re.S)   # одноколоночный учебник: навигация в main
    nx = len(re.findall(r'<p class="xlink">', raw))
    raw = re.sub(r'<p class="xlink">.*?</p>', ' ', raw, flags=re.S)
    # слои конспекта: итог шага в свёрнутом заголовке — копия строки «→» из тела шага
    raw = re.sub(r'<span class="tl-r">.*?</span>|<button class="openall".*?</button>', ' ', raw, flags=re.S)
    a = words(md_text(open(md_path).read(), drop_head=True))
    b = words(visible_text(raw))
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    lost, added = [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag in ('delete', 'replace') and i2 - i1 >= minrun:
            lost.append(' '.join(a[i1:i2]))
        if tag in ('insert', 'replace') and j2 - j1 >= minrun:
            added.append(' '.join(b[j1:j2]))
    print(f'слов в MD: {len(a)} · слов в HTML: {len(b)} · иллюстраций: {nfig}'
          f' · перекрёстных ссылок: {nx}')
    print('скрипт страницы:', js_ok(parts[0]))
    print('страниц:', len(parts))
    if len(parts) > 1:
        blocks = parse(open(md_path).read())
        while blocks and blocks[0][0] in ('h1', 'h2', 'h3'):
            blocks.pop(0)
        heads = [v for k, v in blocks if k in ('h1', 'h2', 'h3', 'h4')]
        pages = norm(visible_text('\n'.join(open(f).read() for f in parts)))
        # без пробелов: тег <code> в заголовке оставляет пробел перед «?» и «)» — заголовок на месте, а сверка его не видела
        nosp = pages.replace(' ', '')
        lost_t = [h for h in heads if norm(h).replace(' ', '') not in nosp]
        print('заголовки в тексте страниц: %d из %d' % (len(heads) - len(lost_t), len(heads)))
        for h in lost_t:
            print('  ✗ заголовок', h)
    print(f'потеряно фрагментов (≥{minrun} слов): {len(lost)}')
    for x in lost:
        print('  ✗', x[:120])
    print(f'дописано фрагментов (≥{minrun} слов): {len(added)}')
    for x in added:
        print('  +', x[:120])
    return len(lost) + len(added)

TEMPLATE = open(__file__.replace('md2html.py', 'md2html_template.html')).read()
INDEX = open(__file__.replace('md2html.py', 'md2html_index.html')).read()

if __name__ == '__main__':
    if sys.argv[1] == '--check':
        sys.exit(1 if check(sys.argv[2], sys.argv[3]) else 0)
    import os
    src, dst = sys.argv[1], sys.argv[2]
    vis = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
    import glob as _glob
    os.makedirs(dst, exist_ok=True)
    for stale in _glob.glob(os.path.join(dst, '*.html')):
        os.remove(stale)          # имена страниц зависят от нумерации глав
    pages = build_pages(open(src).read(), vis, src_path=src)
    for name, content in pages.items():
        open(os.path.join(dst, name), 'w').write(content)
    print('→ %s: %d страниц' % (dst, len(pages) - 1))
