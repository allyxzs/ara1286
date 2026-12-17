[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

<img src="assets/logo.svg" width="96" alt="ARA 1286 logo">

# ARA 1286 · Commercial Project Consultant

**A light-orange delay diagnosis for commercial projects — bottleneck stage, dominant cause and ranked fixes, local and private.**

![Demo](assets/demo.gif)

## What it does

ARA 1286 **diagnoses bottlenecks and suggests improvements** in commercial projects from numbers you describe in JSON. Each project reports, per stage, planned/actual/wait/rework days, plus handoffs, approvals, blocked tasks, scope changes and team load. From that it computes:

- **delay in days and percent**, waiting share and rework per project;
- the **bottleneck stage** (highest excess + waiting + rework pressure);
- the **dominant delay cause** (waiting queues, rework, approvals, blocked tasks, scope changes, team overload, execution pace);
- a **severity** (healthy, watch, delayed, critical) and an **efficiency score (0–100)**;
- **ranked recommendations** with an estimated saving in days (parallelize waiting queues, quality gate, fast-track approvals, daily unblocking, scope freeze, rebalance load, single owner, split the bottleneck stage).

The web UI is a dark premium **delay diagnosis**: KPI cards, planned-vs-actual bars per project, severity filter pills, a ranked recommendation rail and a JSON box for your own portfolio. The interface is fully **trilingual (EN/PT/ES)** with a visible selector, saved preference, and English by default.

## Demo (fictional projects, fixed date 2026-12-17)

```text
$ ./bin/ara1286 demo
ARA 1286 Commercial Project Consultant — demo (fictional projects) (2026-12-17)
Projects: 7 · Average delay: 33.5% · Total delay: 139.0 d · Waiting: 128.0 d · Rework: 55.0 d
Severity: healthy 1 · watch 1 · delayed 3 · critical 2 · Most common bottleneck: delivery

Diagnosis (worst delay first):
  C-207 Insurance Claims Portal    delay  39.0 d ( 67.2%)  critical bottleneck delivery   cause scope      efficiency 23.1
  C-201 Retail Chain Rollout       delay  26.0 d ( 49.1%)  critical bottleneck approval   cause approvals  efficiency 43.0
  ...
Top recommendations (potential saving 181.4 days):
  [high] C-207 save ~14.4 d — Parallelize work stuck in waiting queues (SLA per queue)
  [medium] C-207 save ~11.2 d — Daily unblocking ritual for stalled tasks
```

![Diagnosis screenshot](assets/print.png)

![Planned vs actual chart](assets/grafico.svg)

## How to run

Requires Python 3.10+. Standard library only, zero dependencies, no install step.

```bash
./bin/ara1286 demo                                # offline demo
./bin/ara1286 demo --json                         # demo as JSON
./bin/ara1286 diagnose exemplo/projetos.json      # your projects from JSON
./bin/ara1286 diagnose file.json --json           # full diagnosis as JSON
./bin/ara1286 grafico                             # write assets/grafico.svg
./bin/ara1286 serve                               # diagnosis at http://127.0.0.1:12860/
./bin/ara1286 --version
make check                                        # tests + chart diff + demo + example
```

Input JSON: a list of projects, or `{"projects":[...]}`. Each project: `id`, `name`, `stages` (list of `{name, plannedDays, actualDays, waitDays, reworkDays}`), `handoffs`, `approvals`, `blockedTasks`, `totalTasks`, `scopeChanges`, `teamLoadPct` (optionally `client`). See `exemplo/projetos.json`.

## API (local only)

| Endpoint | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1286","porta":12860}` |
| `GET /api/demo` | Demo diagnosis as JSON |
| `POST /api/diagnose` | Body: projects JSON → full diagnosis |

## Tests

```bash
python3 -m unittest discover -s tests -v   # core, i18n key parity, READMEs, HTTP server
make check                                 # the above + deterministic chart diff
```

## Privacy

Local and private: the server binds only to `127.0.0.1:12860`, there is no account, no telemetry, no external network and no dependency. Your project numbers never leave the machine.

## Honest limits

Cause scores and day savings are transparent heuristics for discussion, not measurements: the consultant reasons over the indicators you supply and cannot see your contracts, team or client. It does not replace your own project review or a professional consultant.

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
