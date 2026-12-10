"""Exercise both drift directions against an actual Git diff."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


CHECKER = Path(__file__).resolve().parents[2] / "TGC/tools/check_1966_submod_drift.py"


class DriftTests(unittest.TestCase):
    def test_reverse_uses_definition_identity_and_preserves_carriers(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                subprocess.run(["git", *args], cwd=root, capture_output=True, check=True)

            git("init", "--quiet")
            paths = [root / p for p in ("Core/technologies/navy_tech.txt",
                                       "Late/technologies/navy_tech.txt",
                                       "Core/technologies/other.txt",
                                       "Late/interface/buildunit.gui")]
            for p in paths:
                p.parent.mkdir(parents=True, exist_ok=True)
            core, late, other, carrier = paths
            shared = "# legacy comment \x85 remains on one Git line\ncommon = {\n    carrier_limit = 5\n}\n"
            exclusive = "timeline_only = {\n    carrier_limit = 5\n}\n"
            moved = "shared_elsewhere = {\n    generic = 1\n}\n"
            core.write_bytes((shared + "unrelated = {\n    carrier_limit = 6\n}\n").encode("latin-1"))
            late.write_bytes((shared + exclusive + moved).encode("latin-1"))
            other.write_text(moved, encoding="utf-8")
            carrier.write_text("frame = { name = old }\n", encoding="utf-8")
            git("add", ".")
            git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                "-c", "commit.gpgsign=false", "-c", "core.hooksPath=.",
                "commit", "--quiet", "-m", "Baseline")

            def check():
                code = (
                    "import sys; sys.path.insert(0, sys.argv.pop(1)); "
                    "import check_1966_submod_drift as drift; "
                    "drift.WATCHED_RELATIVE_PATHS = ['interface/buildunit.gui']; raise SystemExit(drift.main())"
                )
                return subprocess.run(
                    [sys.executable, "-B", "-c", code, str(CHECKER.parent), "--core-root", "Core",
                     "--timeline-root", "Late", "--reverse", "--fail-on-warn"],
                    cwd=root, capture_output=True, text=True, encoding="utf-8",
                )

            no_drift = shared + exclusive.replace("carrier_limit = 5", "ordinary = 7") + moved
            late.write_bytes(no_drift.encode("latin-1"))
            carrier.write_text("frame = { name = new }\n", encoding="utf-8")
            result = check()
            self.assertEqual(result.returncode, 0, result.stderr or result.stdout)
            self.assertIn("2 changed line(s) in existing Timeline-exclusive definitions", result.stdout)
            self.assertIn("timeline carrier has no current core counterpart", result.stdout)

            # A matching line in another Core definition and a second copy in
            # Timeline each used to hide a generic addition or removal.
            late.write_bytes(no_drift.replace(shared, shared.replace("= 5", "= 6")).encode("latin-1"))
            result = check()
            self.assertEqual(result.returncode, 1, result.stderr or result.stdout)
            self.assertIn("1 changed timeline line(s)", result.stdout)
            self.assertIn("1 distinct removed line(s)", result.stdout)

            late.write_bytes(no_drift.replace("generic = 1", "generic = 2").encode("latin-1"))
            other.unlink()
            result = check()
            self.assertEqual(result.returncode, 1, result.stderr or result.stdout)
            self.assertIn("generic = 2", result.stdout)

    def test_undocumented_override_warns_on_generic_deletion_in_either_direction(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)

            def git(*args):
                subprocess.run(["git", *args], cwd=root, capture_output=True, check=True)

            git("init", "--quiet")
            removed = b"    name = caf\xe9\n"
            shared = b"effect = {\n" + removed + b"    generic_fix = yes\n}\n"
            paths = {}
            for layer in ("Core", "Late"):
                path = root / layer / "events/new_override.txt"
                path.parent.mkdir(parents=True)
                path.write_bytes(shared)
                paths[layer] = path
            git("add", ".")
            git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                "-c", "commit.gpgsign=false", "-c", "core.hooksPath=.",
                "commit", "--quiet", "-m", "Baseline")

            def check(*flags):
                code = (
                    "import sys; sys.path.insert(0, sys.argv.pop(1)); "
                    "import check_1966_submod_drift as drift; "
                    "drift.WATCHED_RELATIVE_PATHS = []; raise SystemExit(drift.main())"
                )
                return subprocess.run(
                    [sys.executable, "-B", "-c", code, str(CHECKER.parent), "--core-root", "Core",
                     "--timeline-root", "Late", "--fail-on-warn", *flags],
                    cwd=root, capture_output=True, text=True, encoding="utf-8",
                    env={**os.environ, "PYTHONIOENCODING": "utf-8"},
                )

            # Explicit historical carriers are absent in this fixture and independently
            # fail the CLI. Exercise the check on the new shared path with the
            # historical watchlist disabled for the fixture.
            for layer, flags in (("Core", []), ("Late", ["--reverse"])):
                with self.subTest(layer=layer):
                    other = paths["Late" if layer == "Core" else "Core"]
                    changed = shared.replace(removed, b"")
                    paths[layer].write_bytes(changed)
                    result = check(*flags)
                    self.assertEqual(result.returncode, 1, result.stderr or result.stdout)
                    self.assertIn("events/new_override.txt: 1 distinct removed line(s)", result.stdout)
                    other.write_bytes(changed)
                    result = check(*flags)
                    self.assertEqual(result.returncode, 0, result.stderr or result.stdout)
                    for path in paths.values():
                        path.write_bytes(shared)
