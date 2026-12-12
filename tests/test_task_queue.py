import unittest
from tools.task_queue import select_tasks

def issue(title, number=1, state="open", **extra):
    return dict(title=title, number=number, state=state,
                html_url=f"https://example.test/{number}", **extra)

class QueueTests(unittest.TestCase):
    def test_only_research_issues(self):
        rows = [issue("R001 — Baseline"), issue("R002 — PR", pull_request={}),
                issue("R003 — Closed", state="closed"), issue("General question")]
        self.assertEqual([x["id"] for x in select_tasks(rows)], ["R001"])

    def test_stable_sort(self):
        rows = [issue("R010 — Later", 3), issue("R002 — First", 2),
                issue("R002 — Duplicate", 1)]
        self.assertEqual([x["number"] for x in select_tasks(rows)], [1, 2, 3])

    def test_empty(self):
        self.assertEqual(select_tasks([]), [])
