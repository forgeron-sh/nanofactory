"""Deterministic tests of nf-dispatch with stub agents (no LLM). Run: python3 -m unittest discover -s tests"""
import json, os, subprocess, tempfile, unittest

BIN = os.path.join(os.path.dirname(__file__), "..", "plugin", "scripts", "nf-dispatch")


def run(*a, cwd=None):
    return subprocess.run(list(a), cwd=cwd, capture_output=True, text=True, check=True).stdout


def git(cwd, *a):
    return run("git", "-c", "user.email=t@t", "-c", "user.name=t", *a, cwd=cwd)


def ticket(n, title, areas, blocked=""):
    return (f"# NF-{n} {title}\n\nLabels: Task, afk\nDelivery: P-T-1\nBlocked by: {blocked}\n\n## What\nwrite {areas[0]}\n\n"
            f"## Details\n\n- Budget: 30 min\n- Areas: {', '.join(areas)}\n")


class Sim(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.origin = f"{self.tmp}/origin.git"; seed = f"{self.tmp}/seed"
        run("git", "init", "-q", "--bare", "-b", "main", self.origin); os.makedirs(seed)
        git(seed, "init", "-q", "-b", "main")
        os.makedirs(f"{seed}/scripts")
        open(f"{seed}/scripts/check", "w").write("#!/bin/sh\n[ ! -f RED ]\n"); os.chmod(f"{seed}/scripts/check", 0o755)
        open(f"{seed}/shared.txt", "w").write("base\n")
        git(seed, "add", "-A"); git(seed, "commit", "-q", "-m", "base"); git(seed, "push", "-q", self.origin, "main")
        self.seed = seed
        self.nf = f"{self.tmp}/nf"
        run(BIN, "init", "--nf", self.nf, "--origin", self.origin, "--id", "P-T-1", "--title", "Test delivery", cwd=seed)

    def add(self, n, title, areas, blocked=""):
        open(f"{self.nf}/tickets/NF-{n}.md", "w").write(ticket(n, title, areas, blocked))

    def tick(self, **kw):
        return run(BIN, "tick", "--nf", self.nf, *sum([[f"--{k.replace('_','-')}", str(v)] for k, v in kw.items()], []))

    def state(self, n):
        k = n if isinstance(n, str) else f"NF-{n}"
        p = f"{self.nf}/tickets/{k}.json"
        return json.load(open(p))["status"] if os.path.exists(p) else "Todo"

    def pending(self):
        return sorted(f[:-5] for f in os.listdir(f"{self.nf}/jobs") if f.endswith(".json") and not f.endswith(".usage.json")
                      and not os.path.exists(f"{self.nf}/jobs/{f[:-5]}.done") and not os.path.exists(f"{self.nf}/jobs/{f[:-5]}.out"))

    def job(self, j): return json.load(open(f"{self.nf}/jobs/{j}.json"))

    def answer(self, j, out, edit=None):
        """stub agent: optionally edit and commit in the workdir, then write the final message"""
        w = self.job(j)["workdir"]
        if edit:
            for path, text in edit.items():
                os.makedirs(os.path.dirname(f"{w}/{path}") or w, exist_ok=True)
                open(f"{w}/{path}", "w").write(text)
            git(w, "add", "-A"); git(w, "commit", "-q", "--allow-empty", "-m", "work")
        open(f"{self.nf}/jobs/{j}.out", "w").write(out)

    def author_ok(self, j):
        t = self.job(j)["ticket"]; n = t.split("-")[1]
        self.answer(j, "**Done**\nWorks.\n✓ x (cmd)\n", {f"f{n}.txt": "x\n"})

    def reviewer_ok(self, j): self.answer(j, "**Review: valid**\nTried: x.\n")

    def pump(self, who=None, limit=30):
        for _ in range(limit):
            out = self.tick()
            p = self.pending()
            if not p and "delivery Completed" in out: return out
            if not p and "'Human'" in out or not p and "Problem" in out and "pending_jobs []" in out: return out
            for j in p:
                role = self.job(j)["role"]
                (who or {}).get(role, self.author_ok if role == "author" else self.reviewer_ok)(j)
        return out

    def test_happy_path_order_and_landing(self):
        self.add(1, "a", ["f1.txt"]); self.add(2, "b", ["f2.txt"]); self.add(3, "c", ["f3.txt"], "NF-1, NF-2")
        out = self.tick()
        self.assertEqual(self.pending(), ["NF-1.author.1", "NF-2.author.1"])      # NF-3 is blocked
        self.assertEqual(self.state(3), "Todo")
        self.pump()
        self.assertEqual([self.state(i) for i in (1, 2, 3)], ["Done"] * 3)
        files = run("git", "--git-dir", self.origin, "ls-tree", "--name-only", "main").split()
        self.assertEqual(sorted(files), ["f1.txt", "f2.txt", "f3.txt", "scripts", "shared.txt"])
        self.assertTrue(os.path.exists(f"{self.nf}/summary.md"))

    def test_overlapping_areas_run_one_after_the_other(self):
        self.add(1, "a", ["src/"]); self.add(2, "b", ["src/x.py"])
        self.tick(); self.assertEqual(self.pending(), ["NF-1.author.1"])

    def test_parallel_cap(self):
        for i in range(1, 6): self.add(i, "t", [f"f{i}.txt"])
        self.tick(max=2); self.assertEqual(len(self.pending()), 2)

    def test_review_loop_then_human(self):
        self.add(1, "a", ["f1.txt"])
        bad = lambda j: self.answer(j, "**Review: not valid, 1 blocking**\nB1. x\n")
        self.pump({"reviewer": bad})
        self.assertEqual(self.state(1), "Human")
        self.assertIn("review loop", open(f"{self.nf}/digest.md").read())

    def test_review_fix_then_valid(self):
        self.add(1, "a", ["f1.txt"]); n = {"i": 0}
        def rv(j):
            n["i"] += 1
            self.answer(j, "**Review: not valid, 1 blocking**\nB1. x\n" if n["i"] == 1 else "**Review: valid**\n")
        self.pump({"reviewer": rv})
        self.assertEqual(self.state(1), "Done")

    def test_stopped_question_goes_to_digest(self):
        self.add(1, "a", ["f1.txt"])
        self.tick(); self.answer("NF-1.author.1", "**Stopped**\nNeed from you: which currency?\n")
        self.tick()
        self.assertEqual(self.state(1), "Human"); self.assertIn("which currency", open(f"{self.nf}/digest.md").read())

    def test_garbled_retried_once_then_problem(self):
        self.add(1, "a", ["f1.txt"])
        self.tick(); self.answer("NF-1.author.1", "blah")
        self.tick(); self.assertEqual(self.pending(), ["NF-1.author.2"])
        self.answer("NF-1.author.2", "still blah")
        self.tick(); self.assertEqual(self.state(1), "Problem")

    def test_red_check_retried_once(self):
        self.add(1, "a", ["f1.txt"])
        self.tick(); self.answer("NF-1.author.1", "**Done**\nok\n", {"RED": "1\n"})
        self.tick(); self.assertEqual(self.pending(), ["NF-1.author.2"])
        self.answer("NF-1.author.2", "**Done**\nok\n", {"RED": "1\n"})
        self.tick(); self.assertEqual(self.state(1), "Problem")

    def test_conflict_with_delivery_branch_relaunches_author(self):
        # two tickets lie about their areas and edit the same file
        self.add(1, "a", ["f1.txt"]); self.add(2, "b", ["f2.txt"])
        self.tick()
        self.answer("NF-1.author.1", "**Done**\nok\n", {"shared.txt": "one\n", "f1.txt": "x\n"})
        self.answer("NF-2.author.1", "**Done**\nok\n", {"shared.txt": "two\n", "f2.txt": "x\n"})
        self.tick()                                  # both collected; reviews launched for those without conflict
        for j in self.pending():
            if self.job(j)["role"] == "reviewer": self.reviewer_ok(j)
        out = self.tick()
        self.assertTrue(any(self.job(j)["role"] == "author" for j in self.pending()), out)

    def test_outside_scope_many_files_goes_to_human(self):
        self.add(1, "a", ["f1.txt"]); self.tick()
        self.answer("NF-1.author.1", "**Done**\nok\n", {"f1.txt": "x", "a.txt": "x", "b.txt": "x", "c.txt": "x"})
        self.tick(); self.assertEqual(self.state(1), "Human")

    def test_timeout(self):
        self.add(1, "a", ["f1.txt"]); self.tick()
        p = f"{self.nf}/jobs/NF-1.author.1.json"; j = json.load(open(p)); j["created"] -= 99999; json.dump(j, open(p, "w"))
        self.tick(); self.assertEqual(self.state(1), "Problem")

    def test_landing_conflict_with_main_creates_lander_job(self):
        self.add(1, "a", ["shared.txt"]); self.add(9, "Land", ["x"], "NF-1")
        open(f"{self.nf}/tickets/NF-9.md", "a").write("\nLabels: delivery-landing\n")
        self.tick()
        self.answer("NF-1.author.1", "**Done**\nok\n", {"shared.txt": "delivery\n"})
        self.tick(); self.reviewer_ok(self.pending()[0])
        git(self.seed, "checkout", "-q", "main"); open(f"{self.seed}/shared.txt", "w").write("main moved\n")
        git(self.seed, "commit", "-qam", "main moves"); git(self.seed, "push", "-q", self.origin, "main")
        self.tick()
        self.assertTrue(any(".lander." in j for j in self.pending()))

    # ---- the pool: designs and research are entities referenced, not attached
    def add_pool(self, id_, kind, blocked=""):
        open(f"{self.nf}/tickets/{id_}.md", "w").write(f"# {id_} frame it\n\nKind: {kind}\nDelivery: P-T-1\nBlocked by: {blocked}\n\n## What\nframe\n\n## Details\n\n- Budget: 20 min\n")

    def test_design_gates_a_ticket_until_the_owner_agrees(self):
        self.add_pool("DES-1", "design"); self.add(1, "a", ["f1.txt"], "DES-1")
        self.tick()
        j = self.pending()[0]; self.assertIn("framer", j)
        self.answer(j, "**Done**\n## Brief\nOutcome X.\n## Open questions\n[OPEN: q]\n")
        self.tick(); self.assertEqual(self.state("DES-1"), "Human")
        self.assertTrue(os.path.exists(f"{self.nf}/pool/DES-1.md"))
        self.assertEqual(self.pending(), [])                       # NF-1 still waits for the owner
        run(BIN, "accept", "DES-1", "--nf", self.nf); self.tick()
        self.assertEqual(self.pending(), ["NF-1.author.1"])
        self.assertIn("agreed", self.job("NF-1.author.1")["prompt"])
        self.assertIn("Outcome X", self.job("NF-1.author.1")["prompt"])

    def test_reference_is_read_not_gating_and_flags_drafts(self):
        self.add_pool("RES-1", "research")
        open(f"{self.nf}/pool/RES-1.md", "w").write("## Brief\nanswer\n") if os.path.isdir(f"{self.nf}/pool") else (os.makedirs(f"{self.nf}/pool"), open(f"{self.nf}/pool/RES-1.md", "w").write("## Brief\nanswer\n"))
        self.add(1, "a", ["f1.txt"]); open(f"{self.nf}/tickets/NF-1.md", "a").write("\nRefs: RES-1\n")
        self.tick()
        self.assertIn("NF-1.author.1", self.pending())               # a ref does not block
        self.assertIn("DRAFT", self.job("NF-1.author.1")["prompt"])
        self.assertIn("NF-1 refs RES-1", run(BIN, "refs", "RES-1", "--nf", self.nf))


if __name__ == "__main__":
    unittest.main()
