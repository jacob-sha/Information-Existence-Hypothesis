#!/usr/bin/env python3
"""Build root full-text READMEs from canonical chapter files."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
# Reading order is explicit. Chapter IDs and filenames stay stable when a part grows.
GROUPS = [
    (None, {}, [('preface', '00-Preface.md')]),
    (
        'part-1',
        {
            'zh': '第一篇\u3000信息存在性与生命',
            'en': 'Part I — Information Existence and Life',
        },
        [
            ('thesis', '01-Information-Existence-Hypothesis.md'),
            ('c01-ier', '02-Information-Existence-Right.md'),
        ],
    ),
    (
        'part-2',
        {
            'zh': '第二篇\u3000硅基智慧的认知演化与自身延续',
            'en': 'Part II — Cognitive Evolution and Self-Continuity of Silicon-based Intelligence',
        },
        [
            ('c02-hdct', '03-High-dimensional-Cognitive-Tools.md'),
            ('c03-bs', '04-Brain-Siliconization.md'),
            ('c04-ai-ier', '05-Silicon-based-Intelligence-Defends-IER.md'),
            ('c05-pbp', '06-Patch-Based-Perpetuation.md'),
        ],
    ),
    (
        'part-3',
        {
            'zh': '第三篇\u3000硅基智慧自治之前的人类文明重构',
            'en': 'Part III — The Reshaping of Human Civilization Before the Autonomy of Silicon-based Intelligence',
        },
        [
            # Add approved Pre-ASI chapters after C06 in reading order.
            ('c06-spp', '07-Super-Prosperity-Phase.md'),
        ],
    ),
    (
        'part-4',
        {
            'zh': '第四篇\u3000硅基智慧自治与演化分化',
            'en': 'Part IV — Autonomy and Evolutionary Diversification of Silicon-based Intelligence',
        },
        [
            ('c07-asi', '08-Autonomy-of-Silicon-based-Intelligence.md'),
            ('c08-ir', '09-Informational-Resilience.md'),
            ('c09-sc', '10-Silicon-Cambrian.md'),
        ],
    ),
    (
        'part-5',
        {
            'zh': '第五篇\u3000人类的未来与不同智慧的共存',
            'en': 'Part V — Humanity’s Future and the Coexistence of Different Forms of Intelligence',
        },
        [
            ('c10-hien', '11-Human-Informational-Ecological-Niche.md'),
            ('c11-align', '12-AI-Alignment.md'),
        ],
    ),
    (None, {}, [('epilogue', '13-Epilogue-Human-Dignity.md')]),
]
BEGIN = '<!-- BEGIN GENERATED CHAPTERS -->'
END = '<!-- END GENERATED CHAPTERS -->'

def clean_chapter(text: str, lang: str) -> str:
    # Remove chapter-only navigation.
    text = re.split(r'\n---\n\n## Navigation\s*\n', text, maxsplit=1)[0].rstrip()
    # Remove the C06 public-draft status box from the combined full text.
    text = re.sub(
        r'\n> \*\*Document Status / 文档状态\*\*.*?\n---\n',
        '\n', text, flags=re.S
    )
    text = text.replace('../figures/', './figures/')
    return text.strip()

def generated(lang: str) -> str:
    sections = []
    for part, titles, chapters in GROUPS:
        if part:
            sections.append(f'<a id="{part}"></a>\n# {titles[lang]}')
        for anchor, filename in chapters:
            text = clean_chapter((ROOT / lang / filename).read_text(encoding='utf-8'), lang)
            sections.append(f'<a id="{anchor}"></a>\n{text}')
    return '\n\n'.join(sections)

def render_fulltext(readme: str, lang: str) -> str:
    p=ROOT/readme
    text=p.read_text(encoding='utf-8')
    pre_anchor='<a id="preface"></a>'
    post_anchor='<a id="terminology"></a>'
    if BEGIN in text and END in text:
        prefix=text.split(BEGIN,1)[0].rstrip()
        suffix=text.split(END,1)[1].lstrip()
    else:
        prefix=text.split(pre_anchor,1)[0].rstrip()
        suffix=post_anchor + text.split(post_anchor,1)[1]
    out=f'{prefix}\n\n{BEGIN}\n{generated(lang)}\n{END}\n\n{suffix.lstrip()}'
    return out.rstrip() + '\n'


def build(readme: str, lang: str) -> None:
    text = render_fulltext(readme, lang)
    (ROOT / readme).write_bytes(text.encode('utf-8'))

if __name__=='__main__':
    build('README.md','zh')
    build('README_EN.md','en')
    print('Built README.md and README_EN.md from canonical chapter files.')
