"""Render the repository's top-level Agent Skills as a static catalogue."""
import re
from pathlib import Path
from shutil import copytree, rmtree
from textwrap import wrap
from urllib.parse import urljoin

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markdown_it import MarkdownIt
from resvg_py import svg_to_bytes
from skills_ref.parser import parse_frontmatter

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
DIST = SITE / 'dist'
REPO = 'https://github.com/paulbalaji/skills'
HOST = 'https://skills.pbio.xyz'

# Short summaries and example requests for the index. New skills fall back to
# their frontmatter until they have a tailored example.
PICKS = {
    'comprehensive-review': (
        'Review', 'Review a change from several angles and combine the verified findings.',
        'Review my branch against main. Check correctness, performance and maintainability. '
        'Report the verified findings in severity order. Keep the review local.'),
    'exact-head-pr-review': (
        'Review', 'Check a pull request against its latest commit and reconcile earlier feedback.',
        'Review the pull request for my current branch. Check the latest commit, open threads '
        'and CI status. Report your findings here without posting to GitHub.'),
    'deslop-repository': (
        'Cleanup', 'Find dead code, redundant layers and simpler ways to keep the same behaviour.',
        'Audit this repository for unnecessary complexity. Show the evidence for each removal '
        'and how you would verify it. Leave the code unchanged.'),
    'delete-comment': (
        'Cleanup', 'Identify redundant comments while keeping useful context and tooling directives.',
        'Audit the comments in my diff. Flag the ones that repeat the code, explain what '
        'should stay and estimate the line savings. Keep this read-only.'),
    'optimise-the-fuck-out-of-this': (
        'Performance', 'Find bottlenecks and measure the impact of each fix under the same workload.',
        'Trace the slowest path in this service. Propose a reproducible benchmark and rank '
        'the likely fixes by expected impact. Give me a plan before changing code.'),
    'production-readiness': (
        'Operations', 'Assess a launch, identify blockers and set conditions for pausing the rollout.',
        'Assess this API before we open it to public traffic. Separate verified limits '
        'from assumptions and tell me when to pause the rollout.'),
    'write-like-paul': (
        'Writing', 'Turn technical notes into direct messages, PR descriptions and handoffs.',
        'Draft a short pull request description for this branch. Explain the problem, '
        'what changed and which checks actually ran. Keep it as a draft here.'),
}


def load_skill(path):
    meta, body = parse_frontmatter(path.read_text(encoding='utf-8'))
    name = meta['name']
    if name != path.parent.name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
        raise ValueError(f'Invalid skill name in {path}')
    group, summary, example = PICKS.get(name, ('Other', meta['description'], ''))
    title = name.replace('-', ' ').capitalize()
    if body.startswith('# '):
        heading, _, body = body.partition('\n')
        title = heading[2:].strip()

    md = MarkdownIt('commonmark', {'html': False}).enable('table')
    tokens = md.parse(body)
    sections = []
    for i, token in enumerate(tokens):
        if token.type == 'heading_open' and token.tag == 'h2':
            label = tokens[i + 1].content
            anchor = f'section-{len(sections) + 1}'
            token.attrSet('id', anchor)
            sections.append((anchor, label))
        for child in token.children or []:
            if child.type == 'link_open':
                href = child.attrGet('href')
                child.attrSet('href', urljoin(f'{REPO}/blob/main/{name}/SKILL.md', href))

    return dict(name=name, title=title, group=group, summary=summary, example=example,
                description=meta['description'], version=meta.get('metadata', {}).get('version'),
                content=md.renderer.render(tokens, md.options, {}), sections=sections)


def build():
    skills = [load_skill(path) for path in sorted(ROOT.glob('*/SKILL.md'))]
    if not skills:
        raise ValueError('No skills found')
    order = list(PICKS)
    skills.sort(key=lambda s: order.index(s['name']) if s['name'] in PICKS else len(order))
    groups = list(dict.fromkeys(s['group'] for s in skills))
    install = (ROOT / 'README.md').read_text(encoding='utf-8').split('```prompt\n')[1].split('```')[0]
    templates = Environment(loader=FileSystemLoader(SITE / 'templates'),
                            autoescape=True, undefined=StrictUndefined)
    templates.globals.update(repo=REPO, host=HOST)
    if DIST.exists():
        rmtree(DIST)
    copytree(SITE / 'static', DIST)
    (DIST / 'mark.png').write_bytes(svg_to_bytes(svg_path=str(DIST / 'mark.svg'), width=192))

    def render(template, target, **data):
        output = DIST / target
        output.parent.mkdir(parents=True, exist_ok=True)
        html = templates.get_template(template).render(**data)
        output.write_text(html, encoding='utf-8')

    render('index.html', 'index.html', path='/', skills=skills, groups=groups,
           install=' '.join(install.splitlines()))
    preview = templates.get_template('preview.svg')
    for skill in skills:
        name = skill['name']
        render('skill.html', f'{name}/index.html', path=f'/{name}/', skill=skill,
               install=f'Install the {name} Agent Skill from {REPO}/tree/main/{name} '
                       'using your normal skill installation mechanism. Verify it is discoverable.')
        svg = preview.render(group=skill['group'],
                             title=wrap(skill['title'], 16, max_lines=3, placeholder='…'),
                             summary=wrap(skill['summary'], 42, max_lines=3, placeholder='…'))
        (DIST / name / 'preview.png').write_bytes(
            svg_to_bytes(svg_string=svg, resources_dir=str(DIST)))
    render('404.html', '404.html', path='/404.html')
    print(f'Built catalogue and {len(skills)} skill pages in {DIST}')


if __name__ == '__main__':
    build()
