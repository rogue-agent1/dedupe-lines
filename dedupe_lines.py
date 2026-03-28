#!/usr/bin/env python3
"""dedupe_lines - Remove duplicate lines from files or stdin."""
import sys, hashlib

def dedupe(lines, ignore_case=False, ignore_blank=False, count=False):
    seen = {}
    result = []
    for line in lines:
        key = line.strip().lower() if ignore_case else line.strip()
        if ignore_blank and not key: continue
        if key not in seen:
            seen[key] = 0
            result.append(line)
        seen[key] += 1
    if count:
        return [(seen[l.strip().lower() if ignore_case else l.strip()], l) for l in result]
    return [(1, l) for l in result]

def main():
    args = sys.argv[1:]
    icase = '-i' in args or '--ignore-case' in args
    iblank = '--no-blank' in args
    show_count = '-c' in args or '--count' in args
    inplace = '--inplace' in args
    files = [a for a in args if not a.startswith('-')]
    
    if not files:
        lines = sys.stdin.readlines()
        for cnt, line in dedupe(lines, icase, iblank, show_count):
            if show_count: print(f"{cnt:>4} {line}", end='')
            else: print(line, end='')
        return
    
    for f in files:
        with open(f) as fh: lines = fh.readlines()
        results = dedupe(lines, icase, iblank, show_count)
        if inplace:
            with open(f,'w') as fh:
                for _, line in results: fh.write(line)
            print(f"{f}: {len(lines)} -> {len(results)} lines")
        else:
            for cnt, line in results:
                if show_count: print(f"{cnt:>4} {line}", end='')
                else: print(line, end='')

if __name__ == '__main__': main()
