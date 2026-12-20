#!/usr/bin/env python3
"""Merge the canonical Hugo pages; run from any working directory (Python 3.11+)."""
import argparse
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tomllib
import json

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / 'build'
OUT = BUILD / 'out'
FRONT = ['copyright', 'preface']
PARTS = [
    ('I', 'The Puzzle of Species', ['01-watching', '02-species', '03-cohesion']),
    ('II', 'How Populations Split', ['04-separation', '05-ecology', '06-contact', '07-choice', '08-incompatibility', '09-hybrids']),
    ('III', 'The Dynamics of Diversification', ['10-rarity', '11-branching', '12-merging', '13-radiation', '14-opportunity']),
    ('IV', 'Bringing It Together', ['15-synthesis']),
]
BACK = ['bibliography', 'further-reading', 'about-author']
ORDER = FRONT + [s for _, _, group in PARTS for s in group] + BACK
HEADING = re.compile(r'^(#{2,6}) (.+?) \{#([a-z0-9-]+)\}\s*$', re.M)
RELREF = re.compile(r'\{\{<\s*relref\s+"([^"\n]+)"\s*>\}\}')
DIAGRAM = re.compile(r'^\{\{<\s*diagram\s+(.+?)\s*>\}\}\s*$', re.M)
LOCAL = re.compile(r'(?<=\]\()#([a-zA-Z0-9-]+)(?=\))')


def fail(message):
    raise ValueError(message)


def load():
    pages = {}
    ids = set(ORDER) | {'contents', 'back-matter'} | {f'part-{p.lower()}' for p, _, _ in PARTS}
    actual = {p.stem for p in (ROOT / 'content').glob('*.md')} - {'_index'}
    if actual != set(ORDER):
        fail(f'Update explicit reading order: missing {set(ORDER)-actual}; extra {actual-set(ORDER)}')
    for stem in ORDER:
        raw = (ROOT / 'content' / f'{stem}.md').read_text(encoding='utf-8')
        match = re.fullmatch(r'\+\+\+\s*\n(.*?)\n\+\+\+\s*\n(.*)', raw, re.S)
        if not match:
            fail(f'{stem}: expected TOML front matter')
        meta = tomllib.loads(match[1])
        body = match[2].strip()
        for p, _, group in PARTS:
            if stem in group and (meta.get('part') != p or meta.get('weight') != int(stem[:2])):
                fail(f'{stem}: chapter metadata disagrees with reading order')
        sections = {m[3]: f'{stem}-{m[3]}' for m in HEADING.finditer(body)}
        if len(sections) != len(list(HEADING.finditer(body))):
            fail(f'{stem}: duplicate section anchor')
        if any(not HEADING.fullmatch(line) for line in body.splitlines() if re.match(r'^#{1,6} ', line)):
            fail(f'{stem}: every section needs an explicit ID and level >= 2')
        figures = {}
        for m in DIAGRAM.finditer(body):
            attrs = dict(token.split('=', 1) for token in shlex.split(m[1]))
            if set(attrs) != {'id', 'number', 'file', 'alt', 'caption'} or not all(attrs.values()):
                fail(f'{stem}: invalid diagram attributes')
            anchor = 'fig-' + attrs['id']
            if anchor in figures:
                fail(f'{stem}: duplicate figure ID {anchor}')
            path = ROOT / 'static' / 'figures' / attrs['file']
            if Path(attrs['file']).name != attrs['file'] or path.suffix != '.svg' or not path.is_file():
                fail(f'{stem}: missing or invalid diagram {path}')
            figures[anchor] = attrs
        new_ids = set(sections.values()) | set(figures)
        if ids & new_ids or len(new_ids) != len(sections) + len(figures):
            fail(f'{stem}: nonunique publication anchor')
        ids.update(new_ids)
        pages[stem] = (meta, body, sections, figures)
    return pages, ids


def asset(attrs, target):
    source = ROOT / 'static' / 'figures' / attrs['file']
    ext = 'png' if target == 'epub' else 'pdf'
    dest = OUT / 'assets' / source.with_suffix('.' + ext).name
    dest.parent.mkdir(parents=True, exist_ok=True)
    args = ['inkscape', str(source), f'--export-filename={dest}']
    args += ['--export-width=2160'] if ext == 'png' else ['--export-text-to-path']
    if not dest.exists() or dest.stat().st_mtime < source.stat().st_mtime:
        subprocess.run(args, check=True, stdout=subprocess.DEVNULL)
    return dest.relative_to(ROOT).as_posix()


def merge(target):
    pages, ids = load()
    epub = target == 'epub'
    def page(stem, level=1):
        meta, body, sections, figures = pages[stem]
        def anchor(name, fragment):
            if name not in pages:
                fail(f'{stem}: unknown linked page {name}')
            if not fragment:
                return name
            _, _, keys, figs = pages[name]
            if fragment in keys:
                return keys[fragment]
            if fragment in figs:
                return fragment
            fail(f'{stem}: missing target {name}#{fragment}')
        # Local links first; relrefs have not yet been replaced.
        body = LOCAL.sub(lambda m: '#' + anchor(stem, m[1]), body)
        def ref(m):
            path, _, fragment = m[1].partition('#')
            return '#' + anchor(Path(path).stem if path else stem, fragment)
        body = RELREF.sub(ref, body)
        body = HEADING.sub(lambda m: f'{m[1]}{"#" * (level-1)} {m[2]} {{#{sections[m[3]]}}}', body)
        def figure(m):
            attrs = dict(token.split('=', 1) for token in shlex.split(m[1]))
            path = asset(attrs, target)
            caption = f'Figure {attrs["number"]}. {attrs["caption"]}'
            # Lua turns this into a native Figure, retaining separate image alt text.
            return (f'::: {{#fig-{attrs["id"]} .diagram caption={json.dumps(caption, ensure_ascii=False)}}}\n'
                    f'![{attrs["alt"]}]({path})\n:::\n')
        body = DIAGRAM.sub(figure, body)
        if '{{<' in body or '{{%' in body:
            fail(f'{stem}: unsupported Hugo shortcode remains')
        title = meta['title']
        if epub and 'part' in meta:
            title = f'{meta["weight"]}. {title}'
        attr = f'#{stem}'
        if epub and stem in FRONT:
            attr += ' epub:type=' + ('copyright-page' if stem == 'copyright' else 'preface')
        if epub and stem == 'bibliography':
            attr += ' epub:type=bibliography'
        return f'{"#"*level} {title} {{{attr}}}\n\n{body}'
    if epub:
        blocks = [page(s) for s in FRONT]
        # Visible contents after preface; Pandoc separately writes its native nav.
        toc = ['# Contents {#contents .unlisted epub:type=toc}']
        for s in FRONT:
            toc.append(f'- [{pages[s][0]["title"]}](#{s})')
        for p, title, group in PARTS:
            toc.append(f'- [Part {p} · {title}](#part-{p.lower()})')
            for s in group:
                toc.append(f'    - [{pages[s][0]["weight"]}. {pages[s][0]["title"]}](#{s})')
        toc.append('- [Back matter](#back-matter)')
        toc += [f'    - [{pages[s][0]["title"]}](#{s})' for s in BACK]
        blocks.append(toc[0] + '\n\n' + '\n'.join(toc[1:]))
        for p, title, group in PARTS:
            blocks.append(f'# Part {p} · {title} {{#part-{p.lower()} epub:type=part}}')
            blocks.extend(page(s, 2) for s in group)
        blocks.append('# Back matter {#back-matter epub:type=backmatter}')
        blocks.extend(page(s, 2) for s in BACK)
    else:
        copyright = page('copyright').replace('# Copyright {#copyright}', r'\copyrightpage{Copyright}', 1)
        blocks = [r'\frontmatter', r'\maketitle', copyright,
                  r'\prefacespacing', page('preface'), r'\restoreprefacespacing',
                  r'\tableofcontents', r'\mainmatter']
        for p, title, group in PARTS:
            blocks.append(r'\part{' + title + '}')
            blocks.extend(page(s) for s in group)
        blocks.append(r'\backmatter')
        blocks.extend(page(s) for s in BACK)
    OUT.mkdir(parents=True, exist_ok=True)
    dest = OUT / ('epub.md' if epub else 'book.md')
    dest.write_text('\n\n'.join(blocks) + '\n', encoding='utf-8')
    print(f'Merged {len(pages)} pages into {dest.relative_to(ROOT)}', flush=True)
    return dest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', choices=['paperback', 'screen', 'epub'])
    parser.add_argument('--source-only', action='store_true')
    args = parser.parse_args()
    for tool in ['inkscape'] + ([] if args.source_only else ['pandoc'] + ([] if args.target == 'epub' else ['xelatex'])):
        if not shutil.which(tool):
            fail(f'{tool} not found on PATH; see build/README.md')
    source = merge(args.target)
    if not args.source_only:
        subprocess.run(['pandoc', '--defaults', f'build/{args.target}.yaml', str(source)], cwd=ROOT, check=True)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f'Build failed: {exc}')
