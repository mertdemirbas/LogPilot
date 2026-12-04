#!/usr/bin/env python3
"""Streaming, local log severity and Oracle error-code summary."""
import argparse
from collections import Counter
import json
import re
import sys

LEVEL = re.compile(r'\b(DEBUG|INFO|NOTICE|WARN(?:ING)?|ERR(?:OR)?|CRITICAL|CRIT|FATAL|ALERT|EMERG(?:ENCY)?)\b', re.I)
ORACLE = re.compile(r'\b(?:ORA|TNS)-\d{5}\b', re.I)
ALIASES = {'WARN': 'WARNING', 'ERR': 'ERROR', 'CRIT': 'CRITICAL', 'EMERG': 'EMERGENCY'}
MAX_LINE = 65536


def summarize(stream):
    levels, codes = Counter(), Counter()
    total = truncated = 0
    while True:
        line = stream.readline(MAX_LINE + 1)
        if not line:
            break
        total += 1
        if len(line) > MAX_LINE:
            truncated += 1
            while line and not line.endswith('\n'):
                line = stream.readline(MAX_LINE + 1)
            levels['UNKNOWN'] += 1
            continue
        match = LEVEL.search(line)
        found = {x.upper() for x in ORACLE.findall(line)}
        if match:
            level = match.group().upper()
            levels[ALIASES.get(level, level)] += 1
        else:
            levels['ERROR' if found else 'UNKNOWN'] += 1
        codes.update(found)
    return {'lines': total, 'truncated_lines': truncated, 'levels': dict(sorted(levels.items())), 'oracle_codes': dict(sorted(codes.items()))}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('file', nargs='?', default='-', help='Text log file or - for stdin')
    p.add_argument('--json', action='store_true')
    args = p.parse_args(argv)
    try:
        if args.file == '-':
            report = summarize(sys.stdin)
        else:
            with open(args.file, encoding='utf-8', errors='replace') as f:
                report = summarize(f)
    except OSError as exc:
        print(f'Log read failed: {exc.strerror or type(exc).__name__}', file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Lines: {report['lines']} (oversized: {report['truncated_lines']})")
        for group in ('levels', 'oracle_codes'):
            print(group + ':')
            for key, count in report[group].items():
                print(f'  {key}: {count}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
