"""Core of ARA 1286 Commercial Project Consultant.

Diagnoses bottlenecks in commercial projects from numbers the user
supplies: per-stage planned/actual/wait/rework days, handoffs, approvals,
blocked tasks, scope changes and team load. It names the bottleneck stage,
the dominant delay cause and ranked improvement suggestions with an
estimated saving in days. Local and private, standard library only.
"""

REFERENCE_DATE = "2026-12-17"

CAUSES = ("waiting", "rework", "approvals", "blocked", "scope", "overload", "execution")


def _num(obj, key, pid):
    v = obj.get(key)
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        raise ValueError(f"project {pid}: {key} must be a number")
    return float(v)


def _validate(raw):
    projects = raw.get("projects") if isinstance(raw, dict) else raw
    if not isinstance(projects, list) or not projects:
        raise ValueError('input must be a non-empty list of projects or {"projects":[...]}')
    seen = set()
    out = []
    for i, p in enumerate(projects):
        if not isinstance(p, dict):
            raise ValueError(f"project #{i + 1}: must be an object")
        pid = str(p.get("id", "")).strip()
        name = str(p.get("name", "")).strip()
        if not pid or not name:
            raise ValueError(f"project #{i + 1}: id and name are required")
        if pid in seen:
            raise ValueError(f"duplicate project id: {pid}")
        seen.add(pid)
        stages = p.get("stages")
        if not isinstance(stages, list) or not stages:
            raise ValueError(f"project {pid}: stages must be a non-empty list")
        clean_stages = []
        for s in stages:
            if not isinstance(s, dict) or not str(s.get("name", "")).strip():
                raise ValueError(f"project {pid}: every stage needs a name")
            st = {"name": str(s["name"]).strip()}
            for k in ("plannedDays", "actualDays", "waitDays", "reworkDays"):
                st[k] = _num(s, k, pid)
                if st[k] < 0:
                    raise ValueError(f"project {pid}: stage {st['name']} {k} must be >= 0")
            if st["plannedDays"] <= 0:
                raise ValueError(f"project {pid}: stage {st['name']} plannedDays must be > 0")
            clean_stages.append(st)
        proj = {"id": pid, "name": name, "client": str(p.get("client", "")),
                "stages": clean_stages}
        for k in ("handoffs", "approvals", "blockedTasks", "totalTasks",
                  "scopeChanges", "teamLoadPct"):
            proj[k] = _num(p, k, pid)
            if proj[k] < 0:
                raise ValueError(f"project {pid}: {k} must be >= 0")
        if proj["blockedTasks"] > proj["totalTasks"]:
            raise ValueError(f"project {pid}: blockedTasks cannot exceed totalTasks")
        if proj["teamLoadPct"] > 200:
            raise ValueError(f"project {pid}: teamLoadPct must be 0..200")
        out.append(proj)
    return out


def _diagnose(p):
    planned = sum(s["plannedDays"] for s in p["stages"])
    actual = sum(s["actualDays"] for s in p["stages"])
    wait = sum(s["waitDays"] for s in p["stages"])
    rework = sum(s["reworkDays"] for s in p["stages"])
    delay = actual - planned
    delay_pct = round(delay / planned * 100, 1) if planned else 0.0
    wait_share = round(wait / actual * 100, 1) if actual else 0.0

    stage_rows = []
    for s in p["stages"]:
        excess = s["actualDays"] - s["plannedDays"]
        stage_rows.append({
            "name": s["name"], "plannedDays": s["plannedDays"],
            "actualDays": s["actualDays"], "waitDays": s["waitDays"],
            "reworkDays": s["reworkDays"], "excessDays": round(excess, 1),
            "pressure": round(max(0.0, excess) + s["waitDays"] + s["reworkDays"], 1),
        })
    bottleneck = max(stage_rows, key=lambda s: (s["pressure"], s["name"]))

    blocked_ratio = (p["blockedTasks"] / p["totalTasks"] * 100) if p["totalTasks"] else 0.0
    cause_scores = {
        "waiting": round(wait_share, 1),
        "rework": round(rework / actual * 100, 1) if actual else 0.0,
        "approvals": round(min(60.0, p["approvals"] * 6), 1),
        "blocked": round(blocked_ratio, 1),
        "scope": round(min(70.0, p["scopeChanges"] * 10), 1),
        "overload": round(min(60.0, max(0.0, p["teamLoadPct"] - 85) * 1.1), 1),
        "execution": round(max(0.0, delay_pct) * 0.6, 1),
    }
    primary_cause = max(CAUSES, key=lambda c: (cause_scores[c], -CAUSES.index(c)))
    severity = ("healthy" if delay_pct <= 5 else "watch" if delay_pct <= 20
                else "delayed" if delay_pct <= 45 else "critical")
    efficiency = round(max(0.0, min(100.0,
                       100 - max(0.0, delay_pct) * 0.9 - wait_share * 0.35
                       - cause_scores["rework"] * 0.3)), 1)

    recs = []
    def add(code, saved, priority):
        if saved >= 0.5:
            recs.append({"projectId": p["id"], "code": code,
                         "estimatedDaysSaved": round(saved, 1), "priority": priority})
    if wait >= 3:
        add("parallelize-waiting", wait * 0.4, "high" if wait_share >= 25 else "medium")
    if rework >= 2:
        add("quality-gate", rework * 0.5, "high" if rework >= 6 else "medium")
    if p["approvals"] >= 4:
        add("fast-track-approvals", min(p["approvals"] * 0.6, 8), "medium")
    if p["blockedTasks"] >= 2:
        add("daily-unblocking", p["blockedTasks"] * 0.8,
            "high" if blocked_ratio >= 25 else "medium")
    if p["scopeChanges"] >= 2:
        add("scope-freeze", p["scopeChanges"] * 0.7, "medium")
    if p["teamLoadPct"] > 100:
        add("rebalance-load", (p["teamLoadPct"] - 100) * 0.15, "high")
    if p["handoffs"] >= 6:
        add("single-owner", (p["handoffs"] - 5) * 0.5, "low")
    if bottleneck["excessDays"] >= 5:
        add("split-bottleneck-stage", bottleneck["excessDays"] * 0.3, "high")
    recs.sort(key=lambda r: -r["estimatedDaysSaved"])

    return {
        "id": p["id"], "name": p["name"], "client": p["client"],
        "plannedDays": round(planned, 1), "actualDays": round(actual, 1),
        "delayDays": round(delay, 1), "delayPct": delay_pct,
        "waitDays": round(wait, 1), "waitSharePct": wait_share,
        "reworkDays": round(rework, 1),
        "bottleneckStage": bottleneck["name"],
        "bottleneckPressure": bottleneck["pressure"],
        "stages": stage_rows, "causeScores": cause_scores,
        "primaryCause": primary_cause, "severity": severity,
        "efficiency": efficiency,
        "handoffs": p["handoffs"], "approvals": p["approvals"],
        "blockedTasks": p["blockedTasks"], "totalTasks": p["totalTasks"],
        "scopeChanges": p["scopeChanges"], "teamLoadPct": p["teamLoadPct"],
        "recommendations": recs,
        "potentialSavingDays": round(sum(r["estimatedDaysSaved"] for r in recs), 1),
    }


def analyze(raw, reference_date=REFERENCE_DATE):
    projects = [_diagnose(p) for p in _validate(raw)]
    projects.sort(key=lambda p: (-p["delayPct"], p["id"]))
    severity_counts = {k: 0 for k in ("healthy", "watch", "delayed", "critical")}
    cause_counts = {}
    bottleneck_counts = {}
    for p in projects:
        severity_counts[p["severity"]] += 1
        cause_counts[p["primaryCause"]] = cause_counts.get(p["primaryCause"], 0) + 1
        bottleneck_counts[p["bottleneckStage"]] = bottleneck_counts.get(p["bottleneckStage"], 0) + 1
    recommendations = [r for p in projects for r in p["recommendations"]]
    recommendations.sort(key=lambda r: -r["estimatedDaysSaved"])
    n = len(projects)
    return {
        "projects": projects,
        "recommendations": recommendations,
        "summary": {
            "referenceDate": reference_date,
            "projectCount": n,
            "averageDelayPct": round(sum(p["delayPct"] for p in projects) / n, 1),
            "totalDelayDays": round(sum(max(0.0, p["delayDays"]) for p in projects), 1),
            "totalWaitDays": round(sum(p["waitDays"] for p in projects), 1),
            "totalReworkDays": round(sum(p["reworkDays"] for p in projects), 1),
            "averageEfficiency": round(sum(p["efficiency"] for p in projects) / n, 1),
            "severityCounts": severity_counts,
            "causeCounts": cause_counts,
            "mostCommonBottleneck": max(bottleneck_counts, key=lambda k: (bottleneck_counts[k], k)),
            "worstProjectId": projects[0]["id"],
            "potentialSavingDays": round(sum(r["estimatedDaysSaved"] for r in recommendations), 1),
        },
    }


def demo_projects():
    def st(name, planned, actual, wait, rework):
        return {"name": name, "plannedDays": planned, "actualDays": actual,
                "waitDays": wait, "reworkDays": rework}
    return [
        {"id": "C-201", "name": "Retail Chain Rollout", "client": "NorthMart",
         "stages": [st("discovery", 10, 12, 3, 1), st("proposal", 8, 15, 6, 2),
                    st("approval", 5, 14, 9, 0), st("delivery", 30, 38, 5, 4)],
         "handoffs": 7, "approvals": 6, "blockedTasks": 5, "totalTasks": 80,
         "scopeChanges": 3, "teamLoadPct": 112},
        {"id": "C-202", "name": "Bank Onboarding Suite", "client": "Banco Serra",
         "stages": [st("discovery", 12, 13, 2, 1), st("design", 15, 26, 4, 8),
                    st("approval", 6, 9, 5, 0), st("delivery", 35, 44, 6, 6)],
         "handoffs": 5, "approvals": 4, "blockedTasks": 9, "totalTasks": 55,
         "scopeChanges": 5, "teamLoadPct": 124},
        {"id": "C-203", "name": "Hotel Booking Refresh", "client": "Vista Hotels",
         "stages": [st("discovery", 8, 8, 1, 0), st("proposal", 7, 9, 2, 1),
                    st("delivery", 25, 27, 2, 1)],
         "handoffs": 3, "approvals": 2, "blockedTasks": 1, "totalTasks": 40,
         "scopeChanges": 1, "teamLoadPct": 88},
        {"id": "C-204", "name": "Logistics Dashboard", "client": "TransVale",
         "stages": [st("discovery", 10, 11, 2, 0), st("design", 14, 18, 3, 4),
                    st("approval", 5, 16, 11, 0), st("delivery", 28, 36, 7, 3)],
         "handoffs": 9, "approvals": 8, "blockedTasks": 6, "totalTasks": 84,
         "scopeChanges": 2, "teamLoadPct": 105},
        {"id": "C-205", "name": "Clinic Scheduling Pilot", "client": "VidaCare",
         "stages": [st("discovery", 9, 9, 2, 1), st("proposal", 6, 7, 1, 0),
                    st("delivery", 20, 20, 1, 1)],
         "handoffs": 2, "approvals": 2, "blockedTasks": 0, "totalTasks": 36,
         "scopeChanges": 0, "teamLoadPct": 76},
        {"id": "C-206", "name": "E-commerce Migration", "client": "Loja Prisma",
         "stages": [st("discovery", 12, 14, 3, 1), st("design", 18, 24, 5, 5),
                    st("approval", 6, 10, 6, 0), st("delivery", 40, 49, 6, 5)],
         "handoffs": 6, "approvals": 5, "blockedTasks": 7, "totalTasks": 104,
         "scopeChanges": 4, "teamLoadPct": 118},
        {"id": "C-207", "name": "Insurance Claims Portal", "client": "Segura+",
         "stages": [st("discovery", 11, 16, 6, 2), st("proposal", 9, 18, 8, 3),
                    st("approval", 6, 18, 13, 0), st("delivery", 32, 45, 9, 6)],
         "handoffs": 11, "approvals": 9, "blockedTasks": 14, "totalTasks": 72,
         "scopeChanges": 6, "teamLoadPct": 136},
    ]


def demo_analysis():
    return analyze(demo_projects())


REC_TEXT = {
    "parallelize-waiting": "Parallelize work stuck in waiting queues (SLA per queue)",
    "quality-gate": "Add a quality gate before delivery to cut rework",
    "fast-track-approvals": "Fast-track approvals with a named approver and deadline",
    "daily-unblocking": "Daily unblocking ritual for stalled tasks",
    "scope-freeze": "Freeze scope per milestone; batch changes",
    "rebalance-load": "Rebalance team load or add capacity",
    "single-owner": "Give the project a single owner to cut handoffs",
    "split-bottleneck-stage": "Split the bottleneck stage into smaller deliverables",
}


def report(a=None, title="demo (fictional projects)"):
    a = a or demo_analysis()
    s = a["summary"]
    lines = [
        f"ARA 1286 Commercial Project Consultant — {title} ({s['referenceDate']})",
        f"Projects: {s['projectCount']} · Average delay: {s['averageDelayPct']}% · "
        f"Total delay: {s['totalDelayDays']} d · Waiting: {s['totalWaitDays']} d · "
        f"Rework: {s['totalReworkDays']} d",
        f"Severity: " + " · ".join(f"{k} {v}" for k, v in s["severityCounts"].items()) +
        f" · Most common bottleneck: {s['mostCommonBottleneck']}",
        "",
        "Diagnosis (worst delay first):",
    ]
    for p in a["projects"]:
        lines.append(
            f"  {p['id']} {p['name']:<26} delay {p['delayDays']:>5} d ({p['delayPct']:>5}%)  "
            f"{p['severity']:<8} bottleneck {p['bottleneckStage']:<10} cause {p['primaryCause']:<10} "
            f"efficiency {p['efficiency']}")
    lines += ["", f"Top recommendations (potential saving {s['potentialSavingDays']} days):"]
    for r in a["recommendations"][:8]:
        lines.append(f"  [{r['priority']}] {r['projectId']} save ~{r['estimatedDaysSaved']} d — "
                     f"{REC_TEXT.get(r['code'], r['code'])}")
    lines += ["", "Note: indicators supplied by you (fictional in the demo). Estimates are",
              "heuristics for discussion, not a substitute for your own project review."]
    return "\n".join(lines) + "\n"


def _esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;")


def chart_svg(a=None):
    """Deterministic SVG: planned vs actual days per demo project."""
    a = a or demo_analysis()
    projects = a["projects"]
    W, H, left, right, top, bottom = 920, 460, 70, 30, 64, 74
    plot_w, plot_h = W - left - right, H - top - bottom
    max_days = max(p["actualDays"] for p in projects) * 1.12
    slot = plot_w / len(projects)
    bar_w = min(30, slot * 0.3)
    def y(v):
        return top + plot_h - (v / max_days) * plot_h
    colors = {"healthy": "#a7f3d0", "watch": "#fde68a", "delayed": "#fdba74", "critical": "#fb923c"}
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
        f'role="img" aria-label="Planned versus actual days per commercial project">',
        f'<rect width="{W}" height="{H}" fill="#17100a"/>',
        f'<text x="{left}" y="34" fill="#fff7ed" font-family="system-ui,sans-serif" font-size="21" '
        f'font-weight="bold">ARA 1286 · Commercial Project Consultant — planned vs actual days</text>',
        f'<text x="{left}" y="54" fill="#d8b48f" font-family="system-ui,sans-serif" font-size="13">'
        f'Fictional demo projects · {a["summary"]["referenceDate"]} · pale bar = planned · orange bar = actual (delay)</text>',
        '<g font-family="system-ui,sans-serif">',
    ]
    for frac in (0, 0.25, 0.5, 0.75, 1.0):
        v = max_days * frac
        parts.append(f'<line x1="{left}" y1="{y(v):.1f}" x2="{W - right}" y2="{y(v):.1f}" stroke="#3a2817"/>')
        parts.append(f'<text x="{left - 10}" y="{y(v) + 4:.1f}" fill="#c9a173" font-size="12" '
                     f'text-anchor="end">{v:.0f}</text>')
    for i, p in enumerate(projects):
        cx = left + slot * i + slot / 2
        for dx, val, fill in ((-bar_w - 2, p["plannedDays"], "#e7d8c4"),
                              (2, p["actualDays"], colors[p["severity"]])):
            parts.append(f'<rect x="{cx + dx:.1f}" y="{y(val):.1f}" width="{bar_w:.1f}" '
                         f'height="{top + plot_h - y(val):.1f}" rx="6" fill="{fill}"/>')
        parts.append(f'<text x="{cx:.1f}" y="{y(p["actualDays"]) - 9:.1f}" fill="#ffedd5" font-size="12.5" '
                     f'font-weight="bold" text-anchor="middle">+{p["delayPct"]:.0f}%</text>')
        parts.append(f'<text x="{cx:.1f}" y="{H - bottom + 24}" fill="#f3ddc2" font-size="12.5" '
                     f'text-anchor="middle">{_esc(p["id"])}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{H - bottom + 44}" fill="#b98d5f" font-size="10.5" '
                     f'text-anchor="middle">{_esc(p["bottleneckStage"])}</text>')
    parts += ["</g>", "</svg>", ""]
    return "\n".join(parts)
