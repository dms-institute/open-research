"""Generate the public research listings from programs.json without network access."""

import argparse
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- programs:start -->"
END = "<!-- programs:end -->"
FORGEJO = "https://git.dmsinstitute.org/DMSI/open-research/src/branch/main/"
GITHUB = "https://github.com/dms-institute/open-research/tree/main/"


def sections(rows):
    seen = set()
    md = ["| Program | Research question or goal | Contribute |", "| --- | --- | --- |"]
    web = ['<details class="program-index"><summary>Browse all research programs and tasks</summary>', '<ul>']
    for title, url, goal, task in rows:
        u = urlparse(url)
        if (title in seen or u.scheme != 'https' or u.netloc not in
                {'dmsinstitute.org', 'git.dmsinstitute.org', 'github.com'}):
            raise ValueError(title)
        seen.add(title)
        links = []
        if task:
            if not re.fullmatch(r'[a-z0-9-]+(?:/[a-z0-9-]+)*', task):
                raise ValueError(task)
            result = task.split('/')[0]
            links = [('Tasks', f'projects/{task}/'), ('Results', f'results/{result}/')]
            for _, path in links:
                if not (ROOT / path / 'README.md').is_file():
                    raise ValueError(path)
        base = FORGEJO if url.startswith(FORGEJO) else ""
        contribution = ' · '.join(f'[{name}]({path})' for name, path in links)
        md.append(f'| [{title}]({url}) | {goal} | {contribution or "[Explore]("+url+")"} |')
        line = f'<li><a href="{escape(url)}">{escape(title)}</a> — {escape(goal)}'
        if links:
            line += f' <a href="{base or GITHUB}{links[0][1]}">Tasks</a>'
        web.append(line + '</li>')
    web.extend(['</ul>', '</details>'])
    local = '\n'.join(md)
    profile = local.replace('](projects/', ']('+GITHUB+'projects/').replace('](results/', ']('+GITHUB+'results/')
    for _, url, _, task in rows:
        if task and url.startswith(FORGEJO):
            for folder in ("projects", "results"):
                path = f"{folder}/{task}/"
                profile = profile.replace(GITHUB + path, FORGEJO + path)
    github = profile.replace('](' + GITHUB, '](')
    return local, profile, '\n'.join(web), github


def update(path, body, check):
    old = path.read_text()
    if old.count(START) != 1 or old.count(END) != 1 or old.index(END) < old.index(START):
        raise ValueError(f'Expected one program section in {path}')
    new = old.split(START)[0]+START+'\n'+body+'\n'+END+old.split(END)[1]
    if old != new:
        if check:
            raise SystemExit(f'Out of date: {path}')
        path.write_text(new)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', type=Path, help='DMSI .github checkout')
    parser.add_argument('--site', type=Path, help='DMSI production site checkout')
    parser.add_argument('--github-readme', type=Path, help='GitHub Open Research README file')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    local, profile, web, github = sections(json.loads((ROOT/'programs.json').read_text()))
    update(ROOT/'README.md', local, args.check)
    if args.profile:
        update(args.profile/'profile/README.md', profile, args.check)
    if args.site:
        update(args.site/'public/research/index.html', web, args.check)
    if args.github_readme:
        update(args.github_readme, github, args.check)
