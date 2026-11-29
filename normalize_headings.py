import glob
import os
import re

NUM = re.compile(r'^(?:PART\s*\d+\.|부록\s*[A-G]\.|\d+[a-zA-Z]?\.)\s*')


def norm(t):
    t = NUM.sub('', t.strip())
    t = re.sub(r'[?\s]+$', '', t)
    return re.sub(r'\s+', ' ', t)


titles = {}
for line in open('TOC.md', encoding='utf-8'):
    m = re.match(r'\s*[-*]\s+\[(.+?)\]\((.+?)\)\s*$', line)
    if m:
        titles[m.group(2)] = m.group(1)

targets = {norm(t) for t in titles.values() if t}
changed = 0

for path, title in titles.items():
    if not os.path.isfile(path):
        continue
    body = open(path, encoding='utf-8').read()
    lines = body.split('\n')
    fence = None
    first = None
    for i, line in enumerate(lines):
        s = line.lstrip()
        if fence is None and (s.startswith('```') or s.startswith('~~~')):
            fence = s[:3]
            continue
        if fence is not None:
            if s.startswith(fence):
                fence = None
            continue
        if first is None and (line.startswith('# ') or line.startswith('## ')):
            first = (i, line.lstrip('#').strip())
        if line.startswith('# '):
            lines[i] = '#' + line
    if first is not None:
        i, text = first
        h = norm(text)
        if h in targets or any(t.startswith(h) and len(h) >= 6 for t in targets):
            del lines[i]
            if i < len(lines) and lines[i].strip() == '' and (i == 0 or lines[i - 1].strip() == ''):
                del lines[i]
    new = '\n'.join(lines)
    if new != body:
        open(path, 'w', encoding='utf-8').write(new)
        changed += 1

print('normalized pages:', changed)
