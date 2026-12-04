# LogPilot

[![Tests](https://github.com/mertdemirbas/LogPilot/actions/workflows/tests.yml/badge.svg)](https://github.com/mertdemirbas/LogPilot/actions/workflows/tests.yml)

A lightweight local text-log summarizer for system administrators, with Oracle ORA/TNS error-code counts. Uses only Python's standard library (3.8+). No database connection, upload or external service.

## Quick start

```sh
python3 logpilot.py examples/sample.log
python3 logpilot.py examples/sample.log --json
journalctl -n 1000 | python3 logpilot.py -
python3 -m unittest discover -s tests -v
```

Counts lines by first recognized severity word, normalizes common abbreviations, and counts each distinct ORA/TNS code once per line. If a line has no severity but has an Oracle code, it is classified ERROR. Otherwise unmatched lines are UNKNOWN. Long lines (over 65,536 characters including newline) are skipped and counted as UNKNOWN. UTF-8 file decoding uses replacement for invalid bytes. Reports contain counts and recognized codes, not raw log text. Exit 0 means processing succeeded, not that the log is error-free; exit 2 on file read or usage errors.

## Limitations
Early heuristic implementation, not a structured syslog parser or Oracle diagnostic advisor. Severity words in message text can cause false classifications. No timestamp parsing, multiline correlation, rotated/compressed file handling or incident root-cause inference yet. Tests use synthetic examples; real production formats require validation.

## Roadmap
Structured Linux and Oracle parsers, time windows, multiple files, configurable thresholds and integration with InfraGuard.

MIT licensed. Contributions welcome; use sanitized logs only.

## Related projects

- [InfraGuard](https://github.com/mertdemirbas/InfraGuard) — Read-only Linux health checks.
- [ClusterWatch](https://github.com/mertdemirbas/ClusterWatch) — Pacemaker XML snapshot analysis.

These are independent early-stage projects; the links do not imply implemented integrations.
