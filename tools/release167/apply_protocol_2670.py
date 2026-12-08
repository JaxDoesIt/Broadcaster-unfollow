#!/usr/bin/env python3
"""Exact upstream167 protocol update on the reviewed160 MCGateway base.

Retains the custom cleanup/reliability/counts implementation. This is a targeted
protocol backport, not a claim that every upstream161-167 change is integrated.
"""
import hashlib,json,sys
from pathlib import Path

def digest(text):return hashlib.sha256(text.encode()).hexdigest()

def apply(root):
    spec=json.loads(Path(__file__).with_name('protocol-2670.json').read_text())
    pending=[]
    for row in spec['files']:
        p=root/row['path']
        if p.is_symlink() or not p.is_file():raise ValueError('Missing/unsafe input: '+row['path'])
        before=p.read_text()
        if digest(before)==row['after']:continue
        if digest(before)!=row['before']:raise ValueError('Unexpected source: '+row['path'])
        after=before
        for old,new in row['replacements']:
            if after.count(old)!=1:raise ValueError('Ambiguous protocol anchor')
            after=after.replace(old,new)
        if digest(after)!=row['after']:raise ValueError('Unexpected protocol output')
        pending.append((p,after))
    for p,after in pending:p.write_text(after)
    return len(pending)

if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('usage: apply_protocol_2670.py isolated-upstream-root')
    print('Protocol26.70 backport applied; changed files:',apply(Path(sys.argv[1]).resolve()))
