#!/usr/bin/env python3
"""Checks the knowledge base: python3 tools/kb_check.py  (prints "check passed" or the problems)."""
import fnmatch, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BREADCRUMB = '**PrIME WCS KB.**'
ENTRY = ['START-HERE.md', 'INDEX.md', 'AGENTS.md']
ID_RX = re.compile(r'^\| (T-\d{3}|W\d{2}|OQ-\d{2}|L\d{2}|Q-\d{2}) \|')
LINK_RX = re.compile(r'\]\(([^)#\s]+)(#[^)]*)?\)')
SECRET_RX = re.compile(r'(?i)(password\s*[=:]\s*\S|passwd|secret\s*[=:]|https?://(?!github\.com)[a-z0-9.-]+\.[a-z]{2,}|:\d{4,5}\b(?!-))')


def files():
    try:
        out = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard'], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout.split('\n')
        return sorted(f for f in out if f)
    except Exception:
        found = []
        for d, dirs, fs in os.walk(ROOT):
            dirs[:] = [x for x in dirs if x != '.git']
            found += [os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, '/') for f in fs]
        return sorted(found)


def main():
    errs, all_files = [], files()
    index = open(os.path.join(ROOT, 'INDEX.md'), encoding='utf-8').read()
    fmap = re.findall(r'^\| `([^`]+)` \|', index.split('## 5. File map', 1)[-1], re.M)
    ids = {}
    for f in all_files:
        if not any(fnmatch.fnmatch(f, p) for p in fmap):
            errs.append('file map: %s has no row in INDEX.md section 5' % f)
        if not f.endswith(('.md', '.sql', '.py')):
            continue
        text = open(os.path.join(ROOT, f), encoding='utf-8').read()
        if f.endswith('.md'):
            if BREADCRUMB not in '\n'.join(text.split('\n')[:4]):
                errs.append('breadcrumb: %s has no breadcrumb line under its H1' % f)
            for n, line in enumerate(text.split('\n'), 1):
                m = ID_RX.match(line)
                if m and not ('<' in line.split('|')[2]):
                    if m.group(1) in ids:
                        errs.append('duplicate ID %s: %s and %s:%d' % (m.group(1), ids[m.group(1)], f, n))
                    ids.setdefault(m.group(1), '%s:%d' % (f, n))
                for lm in LINK_RX.finditer(line):
                    target = lm.group(1)
                    if target.startswith(('http', 'mailto:')):
                        continue
                    path = os.path.normpath(os.path.join(os.path.dirname(f), target)).replace(os.sep, '/')
                    if not (path in all_files or any(x.startswith(path.rstrip('/') + '/') for x in all_files)):
                        errs.append('broken link: %s:%d -> %s' % (f, n, target))
        if f.endswith('.sql') and not text.lstrip().startswith('/*'):
            errs.append('sql header: %s must start with a /* Purpose ... */ header' % f)
        if f.endswith('.sql') and re.search(r'(?i)\b(insert\s+into|update\s+\w+\s+set|delete\s+from|merge\s+into)\b', text):
            errs.append('sql: %s is not read-only' % f)
        if f != 'tools/kb_check.py':
            for n, line in enumerate(text.split('\n'), 1):
                if SECRET_RX.search(line):
                    errs.append('sensitive?: %s:%d looks like a password, host or port; use a placeholder' % (f, n))
    for f in ENTRY:
        size = os.path.getsize(os.path.join(ROOT, f))
        if size >= 20000:
            errs.append('size: %s is %d bytes; entry files must stay under 20,000' % (f, size))
    print('\n'.join(errs) if errs else 'check passed')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
