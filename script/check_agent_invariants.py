#!/usr/bin/env python3
"""Agent-facing invariants for PaperShelf. Fail closed; replaces prose in AGENTS.md."""
from __future__ import annotations
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
errors: list[str] = []

apps = sorted(DIST.glob('*.app')) if DIST.exists() else []
# Allow empty dist (not built yet); if present, only PaperShelf.app
if apps:
    names = [p.name for p in apps]
    if names != ['PaperShelf.app']:
        errors.append(f'dist/ must contain only PaperShelf.app, found: {names}')

# Ban print-based MCP emit in CLI entry if file exists
cli_candidates = list(ROOT.joinpath('Sources').rglob('*CLI*.swift')) + list(ROOT.joinpath('Sources').rglob('*MCP*.swift'))
# Heuristic: flag FileHandle.standardOutput absence near emit docs is hard; check known anti-pattern comment target
for p in ROOT.joinpath('Sources').rglob('*.swift'):
    text = p.read_text(encoding='utf-8', errors='ignore')
    if 'JSONRPC' in text or 'mcp' in p.name.lower():
        if 'print(' in text and 'standardOutput' not in text and 'MCP' in text:
            # soft signal only if both mcp-ish and print without FileHandle
            if 'FileHandle.standardOutput' not in text:
                errors.append(f'{p.relative_to(ROOT)}: MCP-ish Swift uses print without FileHandle.standardOutput')

agents = ROOT / 'AGENTS.md'
if agents.exists():
    t = agents.read_text(encoding='utf-8')
    if 'macsbots' in t:
        errors.append('AGENTS.md contains stale path macsbots')

if errors:
    print('check_agent_invariants: FAIL')
    for e in errors:
        print(' -', e)
    sys.exit(1)
print('check_agent_invariants: OK')
