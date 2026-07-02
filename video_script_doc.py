from docx import Document
from docx.shared import Pt, RGBColor, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# ── Margins ──
for s in doc.sections:
    s.top_margin = Cm(2.5)
    s.bottom_margin = Cm(2.5)
    s.left_margin = Cm(3)
    s.right_margin = Cm(2.5)

# ── Helpers ──
def para(doc, text='', bold=False, italic=False, size=11,
         color=None, align=WD_ALIGN_PARAGRAPH.LEFT,
         space_before=0, space_after=6, font_name='Calibri'):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
        r.font.size = Pt(size)
        r.font.name = font_name
        if color:
            r.font.color.rgb = RGBColor(*color)
    return p

def shading(paragraph, hex_color):
    """Fill paragraph background."""
    pPr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    pPr.append(shd)

def add_border_left(paragraph, color_hex, size=18):
    """Add left border to paragraph (accent bar)."""
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    left = OxmlElement('w:left')
    left.set(qn('w:val'), 'single')
    left.set(qn('w:sz'), str(size))
    left.set(qn('w:space'), '8')
    left.set(qn('w:color'), color_hex)
    pBdr.append(left)
    pPr.append(pBdr)

def script_para(doc, text, indent=True):
    """Serif script paragraph."""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.space_before = Pt(2)
    if indent:
        p.paragraph_format.left_indent = Cm(0.5)
        p.paragraph_format.right_indent = Cm(0.5)
    r = p.add_run(text)
    r.font.name = 'Georgia'
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor(0x1a, 0x1f, 0x1e)
    return p

def script_em(doc, plain_before, emphasis, plain_after='', indent=True):
    """Script paragraph with italic emphasis."""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.space_before = Pt(2)
    if indent:
        p.paragraph_format.left_indent = Cm(0.5)
        p.paragraph_format.right_indent = Cm(0.5)
    for text, ital in [(plain_before, False), (emphasis, True), (plain_after, False)]:
        if text:
            r = p.add_run(text)
            r.font.name = 'Georgia'
            r.font.size = Pt(12)
            r.italic = ital
            r.font.color.rgb = RGBColor(0x1a, 0x1f, 0x1e) if not ital else RGBColor(0xb5, 0x67, 0x3a)
    return p

def section_header(doc, tag, time_str, heading, goal):
    """Draws the block header row."""
    # Tag + time line
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(4)
    r1 = p.add_run(f'  {tag}  ')
    r1.bold = True
    r1.font.size = Pt(9)
    r1.font.name = 'Calibri'
    r1.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Tag colors
    tag_colors = {
        'ХУК':      ('8a1010', 'FEE2E2'),
        'МОСТ':     ('1d4a38', 'DCEDE7'),
        'ИНСАЙТ':   ('7a4010', 'FDF5E8'),
        'ДЕМО':     ('4a1a7a', 'F0ECF8'),
        'ПРИНЦИПЫ': ('1a2a6a', 'E8EEF8'),
        'ТЕЗИС':    ('FFFFFF', '1a1f1e'),
        'ПРИЗЫВ':   ('FFFFFF', 'C4712A'),
    }

    fg, bg = tag_colors.get(tag, ('FFFFFF', '555555'))
    r1.font.color.rgb = RGBColor(*bytes.fromhex(fg))

    # shade the run by adding XML directly — simpler: just use a colored run
    # We'll do it via character highlight isn't perfect in docx,
    # so we style by coloring + bold
    r1.font.color.rgb = RGBColor(*bytes.fromhex(fg))
    r1.font.bold = True

    r2 = p.add_run(f'   {time_str}')
    r2.font.size = Pt(9)
    r2.font.name = 'Calibri'
    r2.font.color.rgb = RGBColor(0x8a, 0x94, 0x90)

    # Heading
    ph = doc.add_paragraph()
    ph.paragraph_format.space_before = Pt(2)
    ph.paragraph_format.space_after = Pt(4)
    rh = ph.add_run(heading.upper())
    rh.bold = True
    rh.font.size = Pt(9)
    rh.font.name = 'Calibri'
    rh.font.color.rgb = RGBColor(0x4a, 0x54, 0x50)
    rh.font.color.rgb = RGBColor(*bytes.fromhex('2e6b54'))

    if goal:
        pg = doc.add_paragraph()
        pg.paragraph_format.space_before = Pt(0)
        pg.paragraph_format.space_after = Pt(8)
        rg = pg.add_run(f'↳ {goal}')
        rg.font.size = Pt(10)
        rg.font.name = 'Calibri'
        rg.italic = True
        rg.font.color.rgb = RGBColor(0x8a, 0x94, 0x90)

def note_para(doc, icon, text, demo=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Cm(0.3)
    p.paragraph_format.right_indent = Cm(0.3)
    ri = p.add_run(f'{icon}  ')
    ri.font.size = Pt(11)
    rt = p.add_run(text)
    rt.font.name = 'Calibri'
    rt.font.size = Pt(10)
    color = (0x3a, 0x10, 0x60) if demo else (0x2a, 0x3d, 0x5a)
    rt.font.color.rgb = RGBColor(*color)
    bg = 'F2ECF8' if demo else 'F0F4F8'
    shading(p, bg)
    return p

def key_phrase(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Cm(1)
    p.paragraph_format.right_indent = Cm(0.5)
    r = p.add_run(text)
    r.font.name = 'Georgia'
    r.font.size = Pt(12)
    r.italic = True
    r.font.color.rgb = RGBColor(0x1a, 0x1f, 0x1e)
    shading(p, 'FDF2E8')
    add_border_left(p, 'C4712A', 24)
    return p

def divider(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run('─' * 75)
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(0xCC, 0xCC, 0xCC)

# ══════════════════════════════════════════════════════════
# TITLE
# ══════════════════════════════════════════════════════════
tp = doc.add_paragraph()
tp.alignment = WD_ALIGN_PARAGRAPH.LEFT
tp.paragraph_format.space_before = Pt(0)
tp.paragraph_format.space_after = Pt(4)
re = tp.add_run('СЦЕНАРИЙ ВИДЕО · Серия об AI в практике · Эпизод 1')
re.font.name = 'Calibri'
re.font.size = Pt(10)
re.bold = True
re.font.color.rgb = RGBColor(0x2e, 0x6b, 0x54)

t = doc.add_paragraph()
t.paragraph_format.space_after = Pt(16)
r = t.add_run('Как я использую искусственный интеллект в коучинге\n— и почему он не заменяет коуча или психотерапевта')
r.font.name = 'Calibri'
r.font.size = Pt(20)
r.bold = True
r.font.color.rgb = RGBColor(0x1a, 0x1f, 0x1e)

# Meta line
m = doc.add_paragraph()
m.paragraph_format.space_after = Pt(4)
for pill in ['Аудитория: специалисты + клиенты из IT', 'Цель: подписка + нормализация AI в терапии', '~5 мин']:
    rm = m.add_run(f'  {pill}  ')
    rm.font.name = 'Calibri'
    rm.font.size = Pt(9)
    rm.font.color.rgb = RGBColor(0x2e, 0x6b, 0x54)
    m.add_run('   ')

divider(doc)

# Research banner
rb = doc.add_paragraph()
rb.paragraph_format.space_before = Pt(10)
rb.paragraph_format.space_after = Pt(16)
rb.paragraph_format.left_indent = Cm(0.4)
rb1 = rb.add_run('Паттерны из исследования: ')
rb1.bold = True
rb1.font.name = 'Calibri'
rb1.font.size = Pt(10)
rb1.font.color.rgb = RGBColor(0x1d, 0x3d, 0x35)
rb2 = rb.add_run(
    'Из 60+ топ-каналов (Huberman, Ali Abdaal, Brené Brown, Veritasium, Johnny Harris) '
    'никто не начинает с биографии. Все начинают с момента, который цепляет зрителя. '
    'Биография появляется позже — коротко и через линзу уникальности.'
)
rb2.font.name = 'Calibri'
rb2.font.size = Pt(10)
rb2.font.color.rgb = RGBColor(0x1d, 0x3d, 0x35)
shading(rb, 'E8F3EE')

# ══════════════════════════════════════════════════════════
# BLOCK 1 — ХУК
# ══════════════════════════════════════════════════════════
section_header(doc, 'ХУК', '0:00 – 0:15',
               'Сцена узнавания — первые слова, которые держат',
               'Зритель думает: «это про меня» — и остаётся')

script_para(doc, 'Ко мне пришёл клиент. Умный, аналитический. Работает в IT.')
script_para(doc, 'Я предложила ему обратить внимание на тело — и он посмотрел на меня и спросил:')
script_em(doc, '', '«А зачем?»')
script_para(doc, '[ пауза ]  И вот тут начинается самое интересное.')

note_para(doc, '💡',
    'Не заполняй паузу после «А зачем?». Пусть повисит. Зритель либо узнаёт себя в этом клиенте, '
    'либо узнаёт своих клиентов. Обе аудитории зацеплены за первые 15 секунд — без единого слова о тебе.')

# ══════════════════════════════════════════════════════════
# BLOCK 2 — МОСТ
# ══════════════════════════════════════════════════════════
section_header(doc, 'МОСТ', '0:15 – 0:35',
               'Кто ты — одним предложением + почему именно ты',
               'Биография как объяснение уникальности, не как резюме')

script_para(doc, 'Меня зовут Таня. Я психолог, embodiment-коуч — и уже 12 лет работаю в IT.')
script_para(doc, 'Поэтому этот вопрос — «а зачем» — я слышу постоянно.')
script_para(doc, 'И я давно перестала с ним бороться. Я нашла другой путь.')

note_para(doc, '🎯',
    '«12 лет в IT» — это не хронология. Это: я понимаю этих людей изнутри. '
    'Произноси именно с этим смыслом.')

# ══════════════════════════════════════════════════════════
# BLOCK 3 — ИНСАЙТ
# ══════════════════════════════════════════════════════════
section_header(doc, 'ИНСАЙТ', '0:35 – 1:30',
               'Главное наблюдение из практики',
               'Специалист думает «именно!» — клиент из IT узнаёт себя')

script_para(doc, 'Люди, которые ко мне приходят, чаще всего — умные, аналитические. Они умеют думать, строить системы, решать задачи.')
script_para(doc, 'Но вот чувствовать тело — это им даётся сложнее.')

p_strong = doc.add_paragraph()
p_strong.paragraph_format.space_after = Pt(6)
p_strong.paragraph_format.space_before = Pt(2)
p_strong.paragraph_format.left_indent = Cm(0.5)
rs = p_strong.add_run('Они живут в голове.')
rs.font.name = 'Georgia'
rs.font.size = Pt(12)
rs.bold = True
rs.font.color.rgb = RGBColor(0x2e, 0x6b, 0x54)

script_para(doc, 'И когда я предлагаю работать с телом — они сопротивляются. Не потому что не хотят. А потому что им нужно сначала понять.')
script_para(doc, 'Однажды я решила не бороться с этим. Я решила зайти через голову.')
script_para(doc, 'Если сначала объяснить человеку, что происходит с его нервной системой — сопротивление исчезает. Появляется пространство.')
script_para(doc, 'И именно для этого я начала использовать AI.')

# ══════════════════════════════════════════════════════════
# BLOCK 4 — ДЕМО
# ══════════════════════════════════════════════════════════
section_header(doc, 'ДЕМО', '1:30 – 3:30',
               'История + показ сайта',
               'Зритель видит инструмент в действии — не презентацию, а живую работу')

note_para(doc, '📱',
    'Показываешь regulyatsiya.netlify.app как в жизни — как будто прямо сейчас на сессии. '
    'Не «сейчас я покажу презентацию», а «вот что я открываю клиенту».',
    demo=True)

script_para(doc, 'Вот конкретный пример. Тот же клиент.')
script_em(doc, 'Он говорит: ', '«У меня тревога. Я не понимаю, откуда.»')
script_para(doc, 'Раньше я бы объясняла. Долго. Словами. Он бы кивал — но оставался бы в голове.')
script_para(doc, 'Сейчас я открываю вот это.   [ показ экрана ]')
script_para(doc, 'Мы смотрим вместе. Я показываю, где он сейчас на этой схеме.')
script_em(doc, 'И в какой-то момент он говорит: ', '«То есть… это не я сломан. Это просто моя нервная система сейчас вот здесь?»')

p_ex = doc.add_paragraph()
p_ex.paragraph_format.space_after = Pt(8)
p_ex.paragraph_format.space_before = Pt(2)
p_ex.paragraph_format.left_indent = Cm(0.5)
rex = p_ex.add_run('Именно.')
rex.font.name = 'Georgia'
rex.font.size = Pt(12)
rex.bold = True
rex.font.color.rgb = RGBColor(0x2e, 0x6b, 0x54)

script_para(doc, 'Это и есть психообразование. Не «с тобой что-то не так». А — вот что происходит. Это нормально. И это можно менять.')
script_para(doc, 'Я люблю сравнивать это с языком. Если ты начинаешь испанский — ты на A0. Это не дефект. Это стартовая точка. И с навыками регуляции — то же самое.')
script_para(doc, 'Мы не оцениваем. Мы просто видим, где человек сейчас. И начинаем двигаться.')

key_phrase(doc, 'Такие инструменты я создаю с помощью AI — и именно AI позволяет делать это быстро, на двух языках, и объяснять сложные вещи простым языком.')

# ══════════════════════════════════════════════════════════
# BLOCK 5 — ПРИНЦИПЫ
# ══════════════════════════════════════════════════════════
section_header(doc, 'ПРИНЦИПЫ', '3:30 – 4:30',
               'Три вещи, которые важно помнить при работе с AI в практике',
               'Переход от демо к принципам — органично, не как новый раздел')

script_para(doc, 'Но когда мы говорим об AI в работе с людьми — я всегда возвращаюсь к трём вещам, которые для меня принципиальны.')

doc.add_paragraph()

# Principle 1
p1h = doc.add_paragraph()
p1h.paragraph_format.space_before = Pt(6)
p1h.paragraph_format.space_after = Pt(3)
p1h.paragraph_format.left_indent = Cm(0.5)
r1n = p1h.add_run('1.  ')
r1n.font.name = 'Calibri'
r1n.font.size = Pt(13)
r1n.bold = True
r1n.font.color.rgb = RGBColor(0xC0, 0xC8, 0xC4)
r1t = p1h.add_run('Понять — это не то же самое, что прожить')
r1t.font.name = 'Calibri'
r1t.font.size = Pt(12)
r1t.bold = True
r1t.font.color.rgb = RGBColor(0x2e, 0x6b, 0x54)

script_para(doc, 'AI может объяснить, визуализировать, показать схему. Но изменения происходят только тогда, когда человек начинает чувствовать это телом. Поэтому после любой психообразовательной части мы всегда возвращаемся к телесной работе. Голова — это вход. Тело — это место, где происходит изменение.')

# Principle 2
p2h = doc.add_paragraph()
p2h.paragraph_format.space_before = Pt(10)
p2h.paragraph_format.space_after = Pt(3)
p2h.paragraph_format.left_indent = Cm(0.5)
r2n = p2h.add_run('2.  ')
r2n.font.name = 'Calibri'
r2n.font.size = Pt(13)
r2n.bold = True
r2n.font.color.rgb = RGBColor(0xC0, 0xC8, 0xC4)
r2t = p2h.add_run('Инструмент не интерпретирует человека')
r2t.font.name = 'Calibri'
r2t.font.size = Pt(12)
r2t.bold = True
r2t.font.color.rgb = RGBColor(0x2e, 0x6b, 0x54)

script_para(doc, 'AI не говорит клиенту «у тебя вот такая проблема» или «ты такой человек». Его задача — помочь увидеть процесс. Что происходит в нервной системе, почему тело реагирует именно так. Всё остальное — выбор, осознание, направление — остаётся за человеком. Всегда.')

# Principle 3
p3h = doc.add_paragraph()
p3h.paragraph_format.space_before = Pt(10)
p3h.paragraph_format.space_after = Pt(3)
p3h.paragraph_format.left_indent = Cm(0.5)
r3n = p3h.add_run('3.  ')
r3n.font.name = 'Calibri'
r3n.font.size = Pt(13)
r3n.bold = True
r3n.font.color.rgb = RGBColor(0xC0, 0xC8, 0xC4)
r3t = p3h.add_run('Это психообразование — не терапия')
r3t.font.name = 'Calibri'
r3t.font.size = Pt(12)
r3t.bold = True
r3t.font.color.rgb = RGBColor(0x2e, 0x6b, 0x54)

script_para(doc, 'Именно поэтому я использую такие инструменты только внутри живой работы — в коучинговой сессии, в группе. AI усиливает контакт, но не заменяет его. Ни один инструмент не заменяет живое присутствие другого человека.')

# ══════════════════════════════════════════════════════════
# BLOCK 6 — ТЕЗИС
# ══════════════════════════════════════════════════════════
section_header(doc, 'ТЕЗИС', '4:30 – 5:00',
               'Главная фраза видео — говоришь медленно, смотришь в камеру',
               'Это то, что зритель запомнит и перескажет')

note_para(doc, '🎬', 'Небольшая пауза перед этим блоком. Прямой взгляд в камеру. Не торопись.')

# Dark thesis block
for line in [
    ('AI не лечит человека.', True),
    ('Он помогает человеку лучше понять себя.', False),
    ('Потому что когда появляется понимание — снижается тревога. А когда снижается тревога — появляется пространство для настоящей работы.', False),
    ('И эта работа происходит только в живом контакте. С собой, своим телом и другим человеком.', False),
]:
    text, is_bold = line
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Cm(0.8)
    p.paragraph_format.right_indent = Cm(0.5)
    r = p.add_run(text)
    r.font.name = 'Georgia'
    r.font.size = Pt(13)
    r.bold = is_bold
    r.font.color.rgb = RGBColor(0x1a, 0x1f, 0x1e)
    if is_bold:
        shading(p, 'E8F3EE')
        add_border_left(p, '2e6b54', 30)
    else:
        shading(p, 'F5F8F6')
        add_border_left(p, 'B8D0C6', 12)

# ══════════════════════════════════════════════════════════
# BLOCK 7 — ПРИЗЫВ
# ══════════════════════════════════════════════════════════
section_header(doc, 'ПРИЗЫВ', '5:00 – 5:20',
               'Подписка + анонс серии',
               'Человек понимает, зачем подписываться')

script_para(doc, 'В этой серии я буду показывать, как именно использую AI в своей практике.')
script_para(doc, 'Не чтобы заменить специалиста. А чтобы сделать психологию понятнее, доступнее, ближе к жизни.')
script_para(doc, 'Если тебе это интересно — подписывайся. Следующий выпуск уже скоро.')
script_para(doc, 'До встречи.')

note_para(doc, '📌', 'В описании видео: ссылка на regulyatsiya.netlify.app — люди захотят открыть сами.')

divider(doc)

# Footer
f = doc.add_paragraph()
f.alignment = WD_ALIGN_PARAGRAPH.CENTER
f.paragraph_format.space_before = Pt(6)
rf = f.add_run('Структура по паттернам: Huberman · Ali Abdaal · Brené Brown · Veritasium · Johnny Harris')
rf.font.name = 'Calibri'
rf.font.size = Pt(9)
rf.font.color.rgb = RGBColor(0x8a, 0x94, 0x90)
rf.italic = True

out = '/home/user/ICDTAI/Video_Script_AI_Coaching.docx'
doc.save(out)
print(f'Saved: {out}')
