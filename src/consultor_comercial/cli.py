"""CLI of ARA 1286 Commercial Project Consultant (Consultor de Projetos
Comerciais): demo, diagnose, grafico, serve, --version."""
import argparse
import json
import sys

from .core import analyze, chart_svg, demo_analysis, report
from .server import serve

HELP = """ARA 1286 · Commercial Project Consultant 1.0.0
A light-orange delay diagnosis for commercial projects — local and private.

Diagnoses bottlenecks from numbers you describe per project: per-stage
planned/actual/wait/rework days, handoffs, approvals, blocked tasks,
scope changes and team load become a bottleneck stage, a dominant delay
cause, severity, efficiency and ranked improvement suggestions with an
estimated saving in days.

Usage:
  ./bin/ara1286 demo                             offline demo (fictional projects)
  ./bin/ara1286 demo --json                      the same demo as JSON
  ./bin/ara1286 diagnose exemplo/projetos.json   diagnose projects from JSON
  ./bin/ara1286 diagnose file.json --json        full diagnosis as JSON
  ./bin/ara1286 grafico                          write assets/grafico.svg
  ./bin/ara1286 grafico out.svg                  write the chart to out.svg
  ./bin/ara1286 serve                            diagnosis at http://127.0.0.1:12860/
  ./bin/ara1286 --version                        version

Input JSON: a list of projects, or {"projects":[...]}. Each project:
  id, name, stages[{name, plannedDays, actualDays, waitDays, reworkDays}],
  handoffs, approvals, blockedTasks, totalTasks, scopeChanges, teamLoadPct
  (optionally client).
"""


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "-v", "version"):
        print("ara1286 1.0.0")
        return 0
    if not argv or argv[0] in ("help", "--help", "-h"):
        print(HELP)
        return 0
    ap = argparse.ArgumentParser(prog="ara1286")
    ap.add_argument("cmd", choices=["demo", "diagnose", "diagnosticar", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            demo = demo_analysis()
            print(json.dumps(demo, indent=2) if a.json else report(demo), end="" if not a.json else "\n")
        elif a.cmd in ("diagnose", "diagnosticar"):
            if not a.arg:
                print("usage: ara1286 diagnose exemplo/projetos.json", file=sys.stderr)
                return 2
            with open(a.arg, encoding="utf-8") as f:
                result = analyze(json.load(f))
            if a.json:
                print(json.dumps(result, indent=2))
            else:
                print(report(result, f"diagnosis of {a.arg}"), end="")
        elif a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out)
        elif a.cmd == "serve":
            serve()
    except (ValueError, OSError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0
