import json
import os
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from consultor_comercial.core import analyze, chart_svg, demo_analysis, demo_projects
from consultor_comercial.server import Handler
from consultor_comercial.web import I18N, PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestDiagnosis(unittest.TestCase):
    def test_demo_shape_and_severity(self):
        a = demo_analysis()
        s = a["summary"]
        self.assertEqual(s["projectCount"], 7)
        self.assertEqual(sum(s["severityCounts"].values()), 7)
        self.assertEqual(s["worstProjectId"], "C-207")
        self.assertGreater(s["totalWaitDays"], 0)
        self.assertGreater(s["potentialSavingDays"], 0)
        self.assertEqual(a["projects"][0]["severity"], "critical")

    def test_bottleneck_and_cause(self):
        a = demo_analysis()
        by_id = {p["id"]: p for p in a["projects"]}
        self.assertEqual(by_id["C-204"]["bottleneckStage"], "approval")
        self.assertIn(by_id["C-207"]["primaryCause"],
                      ("waiting", "approvals", "scope", "blocked", "overload"))
        healthy = by_id["C-205"]
        self.assertEqual(healthy["severity"], "healthy")
        self.assertLessEqual(healthy["delayPct"], 5)

    def test_recommendations_ranked_with_savings(self):
        a = demo_analysis()
        recs = a["recommendations"]
        self.assertTrue(recs)
        savings = [r["estimatedDaysSaved"] for r in recs]
        self.assertEqual(savings, sorted(savings, reverse=True))
        self.assertTrue(all(v >= 0.5 for v in savings))

    def test_on_time_project_has_no_big_saving(self):
        p = {"id": "T", "name": "On time", "stages": [
            {"name": "delivery", "plannedDays": 20, "actualDays": 20,
             "waitDays": 0, "reworkDays": 0}],
            "handoffs": 1, "approvals": 1, "blockedTasks": 0, "totalTasks": 10,
            "scopeChanges": 0, "teamLoadPct": 80}
        a = analyze([p])
        self.assertEqual(a["projects"][0]["delayDays"], 0)
        self.assertEqual(a["projects"][0]["severity"], "healthy")
        self.assertEqual(a["recommendations"], [])

    def test_validation_errors(self):
        with self.assertRaises(ValueError):
            analyze([])
        bad = demo_projects()
        bad[0] = dict(bad[0], stages=[])
        with self.assertRaises(ValueError):
            analyze(bad)
        bad2 = demo_projects()
        bad2[0] = dict(bad2[0], blockedTasks=9999)
        with self.assertRaises(ValueError):
            analyze(bad2)
        with self.assertRaises(ValueError):
            analyze([demo_projects()[0], demo_projects()[0]])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("C-207", chart_svg())
        self.assertIn("ARA 1286", chart_svg())

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/projetos.json"), encoding="utf-8") as f:
            a = analyze(json.load(f))
        self.assertEqual(a["summary"]["projectCount"], 7)
        self.assertEqual(a["summary"]["potentialSavingDays"],
                         demo_analysis()["summary"]["potentialSavingDays"])


class TestTrilingual(unittest.TestCase):
    def test_i18n_keys_identical(self):
        en = sorted(I18N["en"])
        self.assertEqual(sorted(I18N["pt"]), en)
        self.assertEqual(sorted(I18N["es"]), en)
        self.assertGreaterEqual(len(en), 40)
        for lang in ("en", "pt", "es"):
            for k in en:
                self.assertTrue(I18N[lang][k], f"{lang}.{k}")

    def test_page_selector_and_storage(self):
        for needle in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "localStorage", "ara1286-lang", 'lang="en"',
                       "Consultor de Projetos Comerciais",
                       "Consultor de Proyectos Comerciales"]:
            self.assertIn(needle, PAGE)

    def test_readmes_cross_link(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png"]:
                self.assertIn(link, txt, f"{f} -> {link}")


class TestServer(unittest.TestCase):
    def test_endpoints(self):
        server = HTTPServer(("127.0.0.1", 0), Handler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{port}"
        try:
            with urllib.request.urlopen(base + "/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara1286", "porta": 12860})
            with urllib.request.urlopen(base + "/api/demo") as r:
                self.assertEqual(json.load(r)["summary"]["projectCount"], 7)
            req = urllib.request.Request(
                base + "/api/diagnose",
                data=json.dumps({"projects": demo_projects()}).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r)["summary"]["worstProjectId"], "C-207")
            with urllib.request.urlopen(base + "/") as r:
                self.assertIn('data-lang="es"', r.read().decode())
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
