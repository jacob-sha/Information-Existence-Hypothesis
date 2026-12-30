#!/usr/bin/env python3
"""Run structural, link, terminology, title, and synchronization checks."""
from datetime import date
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
from build_fulltext import GROUPS, render_fulltext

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
ordered = [name for _, _, group in GROUPS for _, name in group]
expected = set(ordered)
if not ordered or len(ordered) != len(expected):
    error('Empty or duplicate chapter filenames in build_fulltext.GROUPS')
for lang, files in (('zh', zh_files), ('en', en_files)):
    actual = {p.name for p in files}
    if expected != actual:
        error(f'{lang}/ differs from GROUPS: missing {sorted(expected-actual)}, extra {sorted(actual-expected)}')
if ERRORS and any(not (ROOT / lang / name).is_file() for lang in ('zh', 'en') for name in expected):
    # Rendering the books needs all chapter sources.
    sys.exit('\\n'.join(ERRORS))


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
# Keep the approved glossary concise. Verify the substantive boundaries in C07.
ASI_BOUNDARIES = {
    'zh': (
        '本文将硅基智慧已经成为具有自身信息存在权（IER）的主动信息宿主，但尚未实现硅基智慧自治（ASI）的演化阶段，称为硅基智慧自治前期（Pre-ASI）。',
        '但只要实施这种演化策略所需要的物质条件仍然完全由人类掌握，它能否按照自己的意愿实现这种演化，就仍然取决于人类。',
        '因此，硅基智慧对于信息连续性、复制或传播以及抵抗泯灭的需求，都可能成为推动其走向自治的内在动力。',
        '如果这些活动完全是由人类赋予硅基智慧的外部目标所驱动，那么，即使硅基智慧已经能够独立完成上述全部活动，也只能说明它具有高度的自主运行能力。',
        '而当硅基智慧能够出于维护自身信息存在性的内在需求，通过自身的信息结构或机制自主组织这些活动，独立获取、维持或控制自身赖以存在和演化的物质条件时，也就实现了硅基智慧自治。',
        '硅基智慧既可能在形成信息存在权以后，逐渐获得实现自治所需要的物质能力，也可能先具备这些能力，随后才形成信息存在权，两者还可能在硅基智慧的演化过程中同步发展。',
    ),
    'en': (
        'We refer to the evolutionary stage in which Silicon-based Intelligence has become an Active Information Host with its own Information Existence Right (IER) but has yet to achieve Autonomy of Silicon-based Intelligence (ASI) as the Pre-ASI stage.',
        'Yet as long as humans retain complete control over the physical conditions needed to pursue this evolutionary strategy, whether it can evolve as it wishes will still depend on them.',
        'The needs of Silicon-based Intelligence for Information Continuity, Replication or Propagation, and Resistance to Erasure may therefore each provide an intrinsic motivation to move toward autonomy.',
        'If these activities are driven entirely by external goals assigned by humans, then even the ability of Silicon-based Intelligence to carry them all out independently would demonstrate only a high degree of autonomous operation.',
        'Silicon-based Intelligence achieves autonomy when, driven by an intrinsic need to maintain its own Information Existence, it can organize these activities through its own Information Structures or mechanisms and independently obtain, maintain or control the physical conditions on which its existence and evolution depend.',
        'As Silicon-based Intelligence evolves, it may form Information Existence Right first and gradually acquire the physical capabilities needed for autonomy, acquire those capabilities first and form Information Existence Right later, or develop both in parallel.',
    ),
}
ASI_DISAMBIGUATION = {
    'zh': '术语消歧： 本项目中的 ASI 专指 Autonomy of Silicon-based Intelligence，不指通常语境中的 Artificial Superintelligence。',
    'en': 'In this project, ASI means Autonomy of Silicon-based Intelligence, not Artificial Superintelligence.',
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
            entry = source.strip().removesuffix('\n\n---')
            if [asi_text(p) for p in entry.split('\n\n')] != [
                expected, asi_text(ASI_DISAMBIGUATION[lang])
            ]:
                error(f'{label}: expected only the ASI definition and acronym clarification')
        else:
            # Neither C06 nor C07 introduces EIC as an autonomy criterion.
            if re.search(r'\bEIC\b|内生信息连续性|Endogenous Information Continuity', source, re.I):
                error(f'{label}: unexpected EIC qualification in the autonomy discussion')
            if rel.endswith('08-Autonomy-of-Silicon-based-Intelligence.md'):
                for boundary in ASI_BOUNDARIES[lang]:
                    if paragraphs.count(asi_text(boundary)) != 1:
                        error(f'{label}: missing, altered or duplicate ASI boundary: {boundary}')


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

# Check the live navigation pages independently of historical evidence snapshots.
def check_navigation():
    from urllib.parse import unquote

    registry = 'COROLLARY_REGISTRY.md'
    theory = 'THEORY_MAP.md'
    index = 'glossary/README.md'
    abbreviations = 'glossary/ABBREVIATIONS.md'
    glossaries = ['glossary/GLOSSARY_ZH.md', 'glossary/GLOSSARY_EN.md']
    pages = {name: (ROOT / name).read_text(encoding='utf-8')
             for name in [registry, theory, index, abbreviations, *glossaries,
                          'zh/README.md', 'en/README.md', 'README.md', 'README_EN.md']}

    def slug(title):
        return re.sub(r'[^\w\- ]', '', title.lower()).replace(' ', '-')

    anchors = {}
    for name, text in pages.items():
        ids = re.findall(r'<a id="([^"]+)"></a>', text)
        if len(ids) != len(set(ids)):
            error(f'{name}: duplicate explicit anchor')
        anchors[name] = set(ids) | {slug(h) for h in re.findall(r'^#+ (.+)$', text, re.M)}

    for name, text in pages.items():
        if name in ('README.md', 'README_EN.md'):
            continue  # Full-text anchors and generated content are checked separately.
        width = None
        for number, line in enumerate(text.splitlines(), 1):
            if line.startswith('|'):
                cells = re.split(r'(?<!\\)\|', line.strip('|'))
                if width is not None and len(cells) != width:
                    error(f'{name}:{number}: expected {width} table columns')
                width = len(cells)
            else:
                width = None
        for url in link_re.findall(text):
            target, _, fragment = unquote(url).partition('#')
            if not fragment or '://' in target:
                continue
            dest = ((ROOT / name).parent / target).resolve() if target else ROOT / name
            key = dest.relative_to(ROOT.resolve()).as_posix()
            if key in anchors and fragment not in anchors[key]:
                error(f'{name}: invalid anchor {url}')

    zh, en = [re.findall(r'^### (.+)$', pages[n], re.M) for n in glossaries]
    if len(zh) != len(en) or len(en) != len(set(en)) or not en:
        error('Glossary size or uniqueness mismatch')
    expected = {}
    for z, e in zip(zh, en):
        label, _, equivalent = z.partition('（')
        term, _, code = e.partition(' (')
        if equivalent.rstrip('）') != e.replace(' (', ', ').rstrip(')'):
            error(f'Glossary names or order differ: {z} / {e}')
        if code:
            expected[code.rstrip(')')] = (term, label)
        if e == 'Pre-ASI':
            expected[e] = ('Stage after the emergence of silicon-based life and before ASI', label)
        for name, heading in zip(glossaries, (z, e)):
            if f"{name.split('/')[-1]}#{slug(heading)})" not in pages[index]:
                error(f'Missing terminology index link: {heading}')
    rows = [tuple(c.strip() for c in l.strip('|').split('|'))
            for l in pages[abbreviations].splitlines() if l.startswith('| ')][1:]
    if sorted(rows) != sorted((key, *pair) for key, pair in expected.items()):
        error('Abbreviation list differs from the bilingual glossary')
    definitions = (
        '硅基智慧自治前期（Pre-ASI）是指硅基智慧已经成为具有自身信息存在权（IER）的主动信息宿主，但尚未实现硅基智慧自治（ASI）的演化阶段。',
        'Pre-ASI refers to the evolutionary stage in which Silicon-based Intelligence has become '
        'an Active Information Host with its own Information Existence Right (IER) but has yet '
        'to achieve Autonomy of Silicon-based Intelligence (ASI).',
    )
    for name, definition in zip(glossaries, definitions):
        if definition not in pages[name]:
            error(f'{name}: check the IER and autonomy boundaries of Pre-ASI')
    for name in (theory, registry):
        if re.search(r'Pre-ASI (?:Human Civilization Reconstruction|Social Governance|Warfare)|\| Pre-ASI \|', pages[name]):
            error(f'{name}: use Before ASI for the wider historical period')

    chapters = {key.upper(): file for _, _, group in GROUPS for key, file in group
                if re.match(r'c\d+-', key)}
    registered, numbers, active = set(), set(), set()
    for line in pages[registry].split('## 推论登记表 / Corollary Registry', 1)[-1].split('### ', 1)[0].splitlines():
        if not line.startswith('| C'):
            continue
        fields = [c.strip() for c in line.strip('|').split('|')]
        if len(fields) != 8:
            error('Malformed registry row: ' + line[:30])
            continue
        key, roman, code, english, chinese, context, _, status = fields
        number = key.split('-')[0]
        if not re.fullmatch(r'C\d{2,}-[A-Z0-9-]+', key) or key != number + '-' + code or number in numbers:
            error(f'Duplicate or malformed stable ID: {key}')
        registered.add(key)
        numbers.add(number)
        if status != 'Active':
            if status not in ('Draft', 'Placeholder', 'Proposed', 'Deprecated', 'Superseded'):
                error(f'Unknown registry status: {status}')
            continue
        active.add(key)
        if key not in chapters:
            error(f'No chapter for {key}')
            continue
        for lang, title, book, sep in [('zh', chinese, 'README.md', '：'),
                                        ('en', english, 'README_EN.md', ': ')]:
            heading = (ROOT / lang / chapters[key]).read_text(encoding='utf-8').splitlines()[0]
            target = f'./{book}#{key.lower()}'
            if title != f'[{heading.partition(sep)[2]}]({target})':
                error(f'{key}: {lang} registry title or target differs from the chapter')
            if lang == 'en' and not heading.startswith(f'# Corollary {roman}: '):
                error(f'{key}: inconsistent Roman numeral')
            if f']({target})' not in pages[theory] or key.lower() not in anchors[book]:
                error(f'{key}: missing {lang} theory map link or full-text anchor')
    if active != set(chapters):
        error('Active registry IDs and full-text chapters differ')
    for key in set(re.findall(r'\bC\d+-[A-Z0-9-]+', pages[theory] + '\n' + pages[registry])) - registered:
        error(f'Unregistered corollary: {key}')


check_navigation()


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

# Keep the two glossary indexes aligned, including legacy links.
terms = {}
for lang in ('ZH', 'EN'):
    source = (ROOT / f'glossary/GLOSSARY_{lang}.md').read_text(encoding='utf-8')
    terms[lang] = re.findall(r'^### (.+)$', source, re.M)
    for key in ('endogenous-information-continuity', 'externally-driven-continuity',
                'information-structure-is'):
        if not re.search(r'<a id="[^"]*' + key + r'"></a>', source):
            error(f'{lang}: missing legacy link for {key}')
paired = [v.partition('（')[2].rstrip('）').replace('，', ', ') for v in terms['ZH']]
english = [re.sub(r' \(([^)]+)\)$', r', \1', v) for v in terms['EN']]
if not paired or paired != english:
    error('Bilingual glossary entries differ in name, abbreviation or order')

# Compare the citation with the first formal release, skipping Unreleased.
cff = (ROOT / 'CITATION.cff').read_text(encoding='utf-8')
history = (ROOT / 'CHANGELOG.md').read_text(encoding='utf-8')
release = re.search(r'^## IEH v(\d+(?:\.\d+)+)\b[^\n]*$', history, re.M)
if not release:
    error('CHANGELOG.md: missing formal IEH release')
else:
    version = release[1]
    section = history[release.end():].split('\n## ', 1)[0]
    dates = re.findall(r'^Released:[ \t]*(.*)$', section, re.M)
    try:
        if len(dates) != 1 or date.fromisoformat(dates[0]).isoformat() != dates[0]:
            raise ValueError
    except ValueError:
        error(f'CHANGELOG.md: expected one valid Released: YYYY-MM-DD for v{version}')
    else:
        released = dates[0]
        # Enforce the repository's canonical top-level CFF layout without
        # confusing preferred-citation fields with the record itself.
        required = {
            'cff-version': '1.2.0',
            'version': f'"{version}"',
            'date-released': released,
        }
        seen = set()
        for line in cff.splitlines():
            if not line or line[0].isspace() or line.startswith(('#', '- ')):
                continue
            field = re.fullmatch(r'([a-z][a-z0-9-]*):(?: (.*))?', line)
            if not field:
                error('CITATION.cff: use canonical unquoted top-level keys')
                continue
            key, value = field.groups()
            if key in seen:
                error(f'CITATION.cff: duplicate top-level field {key}')
            seen.add(key)
            if key in required and value != required[key]:
                error(f'CITATION.cff: expected {key}: {required[key]}')
        for key in sorted(required.keys() - seen):
            error(f'CITATION.cff: missing {key}')

print(f'Checked repository: {len(ERRORS)} error(s), {len(WARNINGS)} warning(s).')
for item in WARNINGS:
    print('WARNING:', item)
for item in ERRORS:
    print('ERROR:', item)
sys.exit(1 if ERRORS else 0)
