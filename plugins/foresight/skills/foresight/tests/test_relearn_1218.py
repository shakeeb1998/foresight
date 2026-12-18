"""Regressions found by the 2026-12-18 relearn run (catches.log 2026-12-18)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import domains  # noqa: E402
from fsharness import Harness  # noqa: E402


class MomentNoRecord(Harness):
    def test_moment_no_record_prints_without_opening_the_tripwire(self) -> None:
        self.flag()
        out = self.fs("moment", "dispatch", "--no-record")
        self.assertIn("dispatch", out.stdout.lower())
        self.assertNotIn("tripwires opened: dispatch", self.fs("status").stdout)
        self.fs("moment", "dispatch")
        self.assertIn("tripwires opened: dispatch", self.fs("status").stdout)


class NaFlagsNotOwed(Harness):
    def test_na_flag_leaves_the_brief_and_the_dispatch_gate(self) -> None:
        self.flag()
        r = self.fs("resolve", "FS-01", "na", "no paginated list is touched by this change")
        self.assertEqual(r.returncode, 0, r.stderr)
        brief = self.fs("brief").stdout
        self.assertNotIn("[FS-01]", brief)
        self.assertIn("[FS-02]", brief)
        self.fs("moment", "dispatch")
        self.fill_guards()
        payload = {"tool_name": "Agent", "cwd": str(self.repo), "tool_input": {"prompt": "Build it.\n" + brief}}
        self.assertEqual(self.gate("dispatch", payload), {})

    def test_all_flags_na_means_dispatch_needs_no_brief(self) -> None:
        self.flag()
        for fid in ("FS-01", "FS-02"):
            r = self.fs("resolve", fid, "na", f"read-only analysis agent, writes no code ({fid})")
            self.assertEqual(r.returncode, 0, r.stderr)
        payload = {"tool_name": "Agent", "cwd": str(self.repo), "tool_input": {"prompt": "Summarise these logs."}}
        self.assertEqual(self.gate("dispatch", payload), {})


class NicheDomainInference(unittest.TestCase):
    def test_one_weak_word_does_not_pick_a_niche_domain(self) -> None:
        for q in ("python cli flag ignored; ledger owed list filter",
                  "parse json response from the api",
                  "load balance the workers behind nginx",
                  "credit card form on checkout"):
            got = domains.infer(q)
            self.assertNotIn("accounting", got, q)
            self.assertNotIn("doc-parsing", got, q)

    def test_strong_word_or_two_weak_words_still_pick_it(self) -> None:
        self.assertIn("accounting", domains.infer("post journal entries to the general ledger"))
        self.assertIn("accounting", domains.infer("monthly accounting close"))
        self.assertIn("doc-parsing", domains.infer("extract tables from a pdf"))
        self.assertIn("doc-parsing", domains.infer("import docx requirements"))



class PluralsMatch(Harness):
    def test_plural_query_words_hit_singular_tags(self) -> None:
        out = self.fs("match", "--no-record", "two widgets lists with paginated pages").stdout
        self.assertIn("## widget-list", out)
        self.assertIn("[FS-01]", out)

    def test_words_folds_plurals_only(self) -> None:
        import fs
        self.assertEqual(fs.words("databases runs queries status class"),
                         {"database", "run", "query", "status", "class"})


class SameTaskOnce(Harness):
    def test_a_task_in_two_bundles_prints_once(self) -> None:
        import shutil
        shutil.copytree(self.env["FORESIGHT_OKF"], self.repo / ".foresight" / "okf")
        out = self.fs("match", "--no-record", "widget list page with pagination").stdout
        self.assertEqual(out.count("## widget-list"), 1, out)
        self.assertIn("## other", out)


if __name__ == "__main__":
    unittest.main()
