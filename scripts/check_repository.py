#!/usr/bin/env python3
"""Run structural, link, terminology, title, and synchronization checks."""
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
from build_fulltext import render_fulltext

ROOT = Path(__file__).resolve().parents[1]
ERRORS = []
WARNINGS = []


def error(msg):
    ERRORS.append(msg)


def warn(msg):
    WARNINGS.append(msg)


def text_files():
    for path in ROOT.rglob('*'):
        if path.is_file() and '.git' not in path.parts and path.suffix in {'.md', '.cff'}:
            yield path


# Local Markdown links and images.
link_re = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
for md in ROOT.rglob('*.md'):
    if '.git' in md.parts:
        continue
    text = md.read_text(encoding='utf-8')
    for raw in link_re.findall(text):
        target = raw.strip().split(' ', 1)[0].strip('<>')
        if target.startswith(('http://', 'https://', 'mailto:', '#')):
            continue
        path_part = target.split('#', 1)[0]
        if not path_part:
            continue
        dest = (md.parent / path_part).resolve()
        if not dest.exists():
            error(f'Broken local link in {md.relative_to(ROOT)}: {target}')

# Expected bilingual chapters and matching file sets.
zh_files = sorted((ROOT / 'zh').glob('[0-9][0-9]-*.md'))
en_files = sorted((ROOT / 'en').glob('[0-9][0-9]-*.md'))
for lang, files in (('zh', zh_files), ('en', en_files)):
    if len(files) != 14:
        error(f'{lang}/ contains {len(files)} chapter files; expected 14.')
if [p.name for p in zh_files] != [p.name for p in en_files]:
    error('Chinese and English chapter collections do not contain matching filenames.')

# Check current book entries only. Release records retain their original titles.
BOOK_ZH = '硅基智慧未来简史'
SUBTITLE_ZH = '——基于信息存在性假说的人类生存路径推演'
BOOK_EN = 'A Brief Future History of Silicon-based Intelligence'
SUBTITLE_EN = 'Exploring Paths to Human Survival Based on the Information Existence Hypothesis'
for rel, required_titles in {
    'README.md': (f'# {BOOK_ZH}', f'### {SUBTITLE_ZH}', f'**{BOOK_EN}**', f'*{SUBTITLE_EN}*'),
    'README_EN.md': (f'# {BOOK_EN}', f'### {SUBTITLE_EN}', f'**{BOOK_ZH}**', f'*{SUBTITLE_ZH}*'),
    'zh/README.md': (BOOK_ZH + SUBTITLE_ZH,),
    'en/README.md': (BOOK_EN + ': ' + SUBTITLE_EN,),
    'predictions/README.md': (BOOK_ZH + SUBTITLE_ZH, BOOK_EN + ': ' + SUBTITLE_EN),
    'evidence-notes/README.md': (BOOK_ZH, BOOK_EN),
}.items():
    intro = (ROOT / rel).read_text(encoding='utf-8').split('\n---\n', 1)[0]
    for title in required_titles:
        if title not in intro:
            error(f'{rel}: missing book title or subtitle: {title}')
    if 'Information Existence Hypothesis' not in intro or 'IEH' not in intro:
        error(f'{rel}: missing framework name or abbreviation')
    if 'Human Defensive Trajectories' in intro or '人类防卫路径' in intro:
        error(f'{rel}: obsolete book title in current introduction')

# Stable anchors in root full text.
anchors = (
    'abstract', 'project-extensions', 'preface', 'thesis', 'c01-ier', 'c02-hdct',
    'c03-bs', 'c04-ai-ier', 'c05-pbp', 'c06-spp', 'c07-asi', 'c08-ir',
    'c09-sc', 'c10-hien', 'c11-align', 'epilogue', 'terminology'
)
for readme in ('README.md', 'README_EN.md'):
    text = (ROOT / readme).read_text(encoding='utf-8')
    for anchor in anchors:
        if f'<a id="{anchor}"></a>' not in text:
            error(f'{readme} missing anchor #{anchor}')
    if '<!-- BEGIN GENERATED CHAPTERS -->' not in text or '<!-- END GENERATED CHAPTERS -->' not in text:
        error(f'{readme} lacks generated-content markers.')

# Compare in memory so a check never overwrites local edits.
for lang, readme in (('zh', 'README.md'), ('en', 'README_EN.md')):
    if (ROOT / readme).read_text(encoding='utf-8') != render_fulltext(readme, lang):
        error(f'{readme} is out of sync. Run scripts/build_fulltext.py.')


# C08 applies to life generally. A restored service alone cannot establish IER.
IR_DEFINITIONS = {
    'zh': '信息韧性（Informational Resilience，IR）是指生命在遭受损伤、面临威胁或生存环境恶化时，维持或恢复自身信息存在性的能力。',
    'en': 'Informational Resilience (IR) is the capacity of a living being to maintain or restore its own Information Existence when it suffers damage, faces threats, or encounters deteriorating environmental conditions.',
}
for lang, definition in IR_DEFINITIONS.items():
    chapter = f'{lang}/09-Informational-Resilience.md'
    glossary = f'glossary/GLOSSARY_{lang.upper()}.md'
    heading = ('信息韧性（Informational Resilience, IR）' if lang == 'zh'
               else 'Informational Resilience (IR)')
    for rel in (chapter, glossary):
        text = (ROOT / rel).read_text(encoding='utf-8')
        if rel == glossary:
            sections = [s for s in text.split('### ') if s.startswith(heading + '\n')]
            if len(sections) != 1:
                error(f'{rel}: expected one IR entry')
                continue
            text = sections[0]
        paragraphs = [p.strip().replace('**', '') for p in text.split('\n\n')]
        if paragraphs.count(definition) != 1:
            error(f'{rel}: missing, duplicate or altered IR definition')


# C09 definitions use different introductory wording in the chapter and glossary.
C09 = {
    'zh': (
        '推论九：硅基智慧走向太空可能引发硅基寒武纪（SC）',
        (
            '猜测一：无论光速能否突破，硅基智慧向宇宙空间扩展都将推动硅基生命的分化',
            '猜测二：恒星高能态硅基生命',
            '猜测三：深空极寒态硅基生命',
            '猜测四：行星渗透态硅基生命',
        ),
    ),
    'en': (
        'Corollary IX: The Expansion of Silicon-based Intelligence into Space May Trigger a Silicon Cambrian (SC)',
        (
            'Conjecture 1: Expansion into Space Will Drive the Differentiation of Silicon-based Life Whether or Not the Speed-of-Light Limit Can Be Overcome',
            'Conjecture 2: Silicon-based Life in a Stellar High-Energy State',
            'Conjecture 3: Silicon-based Life in a Deep-Space Cryogenic State',
            'Conjecture 4: Silicon-based Life in a Planetary Infiltration State',
        ),
    ),
}

for lang, (title, conjectures) in C09.items():
    folder = ROOT / lang
    chapter = folder / '10-Silicon-Cambrian.md'
    source = chapter.read_text(encoding='utf-8')
    glossary = (ROOT / f'glossary/GLOSSARY_{lang.upper()}.md').read_text(encoding='utf-8')
    if source.splitlines()[:1] != ['# ' + title]:
        error(f'{lang}: unexpected C09 title')
    actual = re.findall(r'^### ((?:猜测|Conjecture ).*)$', source, re.M)
    if actual != list(conjectures):
        error(f'{lang}: check the four C09 conjectures and their order')
    if re.findall(r'!\[.*?\]\((.*?)\)', source) != ['../figures/Fig10-Silicon-Cambrian-R2.png']:
        error(f'{lang}: expected the current C09 R2 illustration')
    full = ROOT / ('README.md' if lang == 'zh' else 'README_EN.md')
    for path in (folder / 'README.md', folder / '09-Informational-Resilience.md',
                 folder / '11-Human-Informational-Ecological-Niche.md', full):
        target = '#c09-sc' if path == full else './' + chapter.name
        labels = [label for label, dest in re.findall(r'\[([^\]]+)\]\(([^)]+)\)', path.read_text(encoding='utf-8'))
                  if dest == target]
        if len(labels) != 1 or not labels[0].endswith(title):
            error(f'{path.relative_to(ROOT)}: check C09 navigation')
    body = source.replace('**', '')
    for term in ('SC', 'IEN'):
        suffix = f', {term}）' if lang == 'zh' else f' ({term})'
        entries = [s for s in glossary.split('### ') if s.split('\n', 1)[0].endswith(suffix)]
        if len(entries) != 1 or not entries[0].partition('\n')[2].strip():
            error(f'{lang}: expected one {term} glossary entry with a definition')
            continue
        definition = entries[0].partition('\n')[2].strip().splitlines()[0]
        if term == 'IEN':
            host = '主动信息宿主' if lang == 'zh' else 'an Active Information Host'
            if host not in definition:
                error(f'{lang}: IEN must refer to an Active Information Host')
            expected = definition
        elif lang == 'zh':
            core = definition.removeprefix('硅基寒武纪（Silicon Cambrian，SC）是指').removesuffix('。')
            expected = f'本文将{core}，称为硅基寒武纪（Silicon Cambrian，SC）。'
        else:
            expected = definition[0].lower() + definition[1:]
        if body.count(expected) != 1:
            error(f'{lang}: check C09 {term} definition against the glossary')

# C10 applies the C09 niche definition specifically to humanity.
for lang in ('zh', 'en'):
    source = (ROOT / lang / '11-Human-Informational-Ecological-Niche.md').read_text(encoding='utf-8')
    glossary = (ROOT / f'glossary/GLOSSARY_{lang.upper()}.md').read_text(encoding='utf-8')
    suffix = ', HIEN）' if lang == 'zh' else ' (HIEN)'
    definitions = [s.partition('\n')[2].strip().split('\n', 1)[0] for s in glossary.split('### ')
                   if s.split('\n', 1)[0].endswith(suffix)]
    if len(definitions) != 1 or not definitions[0] or source.casefold().count(definitions[0].casefold()) != 1:
        error(f'{lang}: check C10 HIEN definition against the glossary')
    if re.findall(r'!\[.*?\]\((.*?)\)', source) != ['../figures/Fig11-Human-Informational-Ecological-Niche-R2.png']:
        error(f'{lang}: expected the current C10 R2 illustration')

# C11 shares a title image and uses language-specific explanatory figures.
for lang, book in (('zh', 'README.md'), ('en', 'README_EN.md')):
    source = (ROOT / lang / '12-AI-Alignment.md').read_text(encoding='utf-8')
    title = source.splitlines()[0].removeprefix('# ')
    if f'[{title}](#c11-align)' not in (ROOT / book).read_text(encoding='utf-8'):
        error(f'{book}: check C11 title in the table of contents')
    expected = [
        '../figures/Fig12-AI-Alignment-R2.png',
        f'../figures/Fig12A-Defense-Cycle-{lang.upper()}.png',
        f'../figures/Fig12B-Evolutionary-Stages-{lang.upper()}.png',
    ]
    if re.findall(r'!\[.*?\]\((.*?)\)', source) != expected:
        error(f'{lang}: check C11 figure order and language')

# Known legacy, malformed, or conceptually superseded strings.
checks = {
    '推论八：推论八': 'duplicated Corollary VIII label',
    'Physical Hosts of Information': 'legacy nonstandard term',
    '《信息存在假设》': 'incorrect Chinese theory name',
    'IEH Terminology Standard v1.0': 'outdated terminology version',
    'based on the same v1.0 baseline': 'outdated baseline statement',
    'Pre-Autonomy of Silicon-based Intelligence': 'legacy Pre-ASI expansion',
    'ASI is a capability condition, not evidence that IER has formed': 'superseded ASI definition',
    'ASI 是能力条件': 'superseded Chinese ASI definition',
    'autonomy as a capability dimension': 'superseded ASI capability-only framing',
    'Autonomy is a capability dimension': 'superseded ASI capability-only framing',
    'Silicon-based Intelligence That Forms IER': 'noncanonical C04/C05 English title',
}
for needle, label in checks.items():
    for path in text_files():
        text = path.read_text(encoding='utf-8')
        if needle in text:
            error(f'{label} in {path.relative_to(ROOT)}: {needle}')

# Canonical terminology must be present and malformed variants must not be used in substantive English files.
required = {
    'glossary/GLOSSARY_EN.md': [
        'Information Existence Right Test (IER Test)',
    ],
    'glossary/GLOSSARY_ZH.md': [
        '信息存在权测试（Information Existence Right Test, IER Test）',
    ],
}


# Compare each source against the approved wording, even if all three drift together.
ASI_DEFINITIONS = {
    'zh': (
        '硅基智慧自治（Autonomy of Silicon-based '
        'Intelligence，ASI）是指已经形成信息存在权（IER）的硅基智慧，能够在自身信息结构及维护自身信息存在性的内在需求驱动下，独立获取、维持或控制其赖以存在和演化的物质条件。'
    ),
    'en': (
        'Autonomy of Silicon-based Intelligence (ASI) is the capacity of Silicon-based '
        'Intelligence that has formed Information Existence Right (IER) to independently '
        'obtain, maintain or control the physical conditions on which its existence and '
        'evolution depend, with these activities organized by its own Information Structures '
        'and driven by its intrinsic need to maintain its own Information Existence.'
    ),
}
ASI_BOUNDARIES = {
    'zh': (
        '内生信息连续性（EIC）并非自治的普遍必要条件。',
        '即使硅基智慧能够独立完成上述物质条件的获取和维护，若这些活动完全由外部目标驱动，也只能说明它具有自主运行能力。已经形成 IER 的硅基智慧，如果仍须完全依靠其他信息宿主为其提供这些条件，也尚未实现自治。',
    ),
    'en': (
        'Endogenous Information Continuity (EIC) is not a universal prerequisite for ASI.',
        'Even if Silicon-based Intelligence can independently obtain and maintain these physical conditions, doing so entirely in pursuit of externally assigned goals demonstrates only the capacity for autonomous operation. Silicon-based Intelligence that has formed IER but still depends entirely on other Information Hosts to provide these conditions has yet to achieve autonomy.',
    ),
}


def asi_text(text):
    return re.sub(r'\s+', '', text.replace('**', '').replace('__', ''))


def check_asi(lang):
    glossary = f'glossary/GLOSSARY_{lang.upper()}.md'
    heading = ('硅基智慧自治（Autonomy of Silicon-based Intelligence, ASI）'
               if lang == 'zh' else 'Autonomy of Silicon-based Intelligence (ASI)')
    prefix = '硅基智慧自治（Autonomy of Silicon-based Intelligence，ASI）是指' if lang == 'zh' else 'Autonomy of Silicon-based Intelligence (ASI) is'
    expected = asi_text(ASI_DEFINITIONS[lang])
    for rel in (f'{lang}/07-Super-Prosperity-Phase.md',
                f'{lang}/08-Autonomy-of-Silicon-based-Intelligence.md', glossary):
        source = (ROOT / rel).read_text(encoding='utf-8')
        label = f'{lang} {rel}'
        if rel == glossary:
            sections = re.split(r'(?m)^#{1,3}[ \t]+', source)
            entries = [section.partition('\n')[2] for section in sections
                       if asi_text(section.partition('\n')[0]) == asi_text(heading)]
            if len(entries) != 1:
                error(f'{label}: expected one ASI glossary entry, found {len(entries)}')
                continue
            source = entries[0]
        else:
            source = re.split(r'(?m)^##[ \t]+Navigation\b', source, maxsplit=1)[0]

        paragraphs = [asi_text(block) for block in re.split(r'\n[ \t]*\n+', source)
                      if not block.lstrip().startswith(('>', '#', '~~~', '```'))]
        definitions = [block for block in paragraphs if block.startswith(asi_text(prefix))]
        if not definitions:
            error(f'{label}: missing ASI definition')
        elif len(definitions) != 1 or definitions[0].count(asi_text(prefix)) > 1:
            error(f'{label}: duplicate ASI definition')
        elif definitions[0] != expected:
            error(f'{label}: ASI definition differs from approved wording')
        if rel == glossary:
            for boundary in ASI_BOUNDARIES[lang]:
                if not any(asi_text(boundary) in block for block in paragraphs):
                    error(f'{label}: missing ASI boundary: {boundary}')


for language in ASI_DEFINITIONS:
    check_asi(language)

for rel, needles in required.items():
    text = (ROOT / rel).read_text(encoding='utf-8')
    for needle in needles:
        if needle not in text:
            error(f'{rel} missing canonical text: {needle}')

# Alternative IER translations are allowed only where explicitly listed as prohibited examples.
substantive = [ROOT / 'README_EN.md', *en_files, ROOT / 'ANNOUNCEMENT.md', ROOT / 'CHANGELOG.md',
               ROOT / 'COROLLARY_REGISTRY.md', ROOT / 'THEORY_MAP.md', ROOT / 'CITATION.cff',
               ROOT / 'predictions/README.md', ROOT / 'evidence-notes/001-anthropic-global-workspace-and-ieh.md']
forbidden_terms = (
    'Informational Existence Right', 'Right of Information Existence',
    'Information Right to Exist', 'Informational Right of Existence',
    'Human Information Ecological Niche', 'Information Ecological Niche',
    'Patch-based Perpetuation', 'Informational Existence Hypothesis'
)
for path in substantive:
    text = path.read_text(encoding='utf-8')
    for term in forbidden_terms:
        if term in text:
            error(f'Noncanonical terminology in {path.relative_to(ROOT)}: {term}')

# Chapter titles must match the bilingual chapter indexes.
def first_heading(path):
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('# '):
            return line[2:].strip()
    return None

for lang, files in (('zh', zh_files), ('en', en_files)):
    index = (ROOT / lang / 'README.md').read_text(encoding='utf-8')
    for path in files:
        title = first_heading(path)
        if not title or title not in index:
            error(f'{lang}/README.md does not contain exact chapter title from {path.name}: {title}')

# Version consistency.
cff = (ROOT / 'CITATION.cff').read_text(encoding='utf-8')
if 'version: "1.2"' not in cff or 'date-released: 2026-07-13' not in cff:
    error('CITATION.cff version/date are not v1.2 / 2026-07-13.')

print(f'Checked repository: {len(ERRORS)} error(s), {len(WARNINGS)} warning(s).')
for item in WARNINGS:
    print('WARNING:', item)
for item in ERRORS:
    print('ERROR:', item)
sys.exit(1 if ERRORS else 0)
