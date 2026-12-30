"""Filesystem-only cases for the runtime lab commands."""

import argparse
import json
from pathlib import Path
from subprocess import CompletedProcess
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import runtime_lab as lab


class RuntimeLabTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        for name in ("baselines", "fixtures", "scratch", "sessions", "transfer"):
            (self.root / name).mkdir()
        self.protected = self.root / "protected.txt"
        self.protected.write_text("baseline")
        lab.save_json(self.root / "baselines" / "host-protected-paths.json",
                      {"sentinel": str(self.protected)})

    def args(self, **kwargs):
        return argparse.Namespace(lab_root=self.root, run="test", **kwargs)

    def test_alice_mask_reads_the_shared_profile_descriptor(self):
        mod = self.root / "mod"
        mod.mkdir()
        (mod / "TGC.mod").write_text('name = "TGC - The Grand Combination"\n', encoding="ascii")
        (mod / "TGC_Timeline_1966.mod").write_text('name = "TGC - Timeline Extension"\n', encoding="ascii")
        self.assertEqual(lab.alice_lab_mask(self.root, "core"), "TGC - The Grand Combination")
        self.assertEqual(lab.alice_lab_mask(self.root, "core+1966"), "TGC - Timeline Extension")

    def test_rebuild_leaves_protected_file_and_preserves_fixture(self):
        with patch.object(lab, "revision", return_value="a" * 40):
            result = lab.rebuild_smoke(self.args())
        self.assertEqual(result["status"], "pass")
        self.assertEqual(result["changed_scopes"], [])
        states = lab.read_json(self.root / "sessions/test/fixture-states.json")
        self.assertEqual(states["baseline"], states["reconstructed"])
        self.assertNotEqual(states["baseline"], states["mutated"])
        self.assertEqual(list((self.root / "scratch").iterdir()), [])
        self.assertEqual(self.protected.read_text(), "baseline")

    def test_sandbox_maps_only_dedicated_folders(self):
        inputs = self.root / "baselines/admission/input"
        inputs.mkdir(parents=True)
        (inputs / "sentinel.txt").write_text("probe")
        with patch.object(lab, "revision", return_value="a" * 40):
            result = lab.sandbox_config(self.args(baseline="admission", commit="HEAD",
                                                 engine="alice", profile="core", vgpu=False, cache_key=None))
        self.assertFalse(result["launched"])
        config = ElementTree.parse(self.root / "sessions/test/session.wsb")
        self.assertEqual(config.findtext("Networking"), "Disable")
        self.assertEqual(config.findtext("ClipboardRedirection"), "Disable")
        self.assertEqual(config.findtext("ProtectedClient"), "Enable")
        self.assertEqual(config.findtext("vGPU"), "Disable")
        maps = config.findall("MappedFolders/MappedFolder")
        self.assertEqual([element.findtext("ReadOnly") for element in maps], ["true", "true", "false"])
        self.assertEqual(Path(maps[2].findtext("HostFolder")), self.root / "transfer/test/outbox")
        lab.host_check(self.args(phase="before"))
        (inputs / "sentinel.txt").write_text("changed")
        result = lab.host_check(self.args(phase="after"))
        self.assertEqual(result["status"], "fail")
        self.assertEqual(result["changed_scopes"], ["lab-input"])
        with self.assertRaises(ValueError):
            lab.check_profile("alice", "core+extender")

    def test_archive_requires_matching_guest_receipt_and_host_check(self):
        (self.root / "sessions/test").mkdir()
        lab.host_check(self.args(phase="before"))
        lab.host_check(self.args(phase="after"))
        drop = self.root / "transfer/test/outbox/test"
        drop.mkdir(parents=True)
        (drop / "probe.txt").write_text("evidence")
        lab.save_json(drop / "export-sha256.json", lab.snapshot(drop))
        (drop / "probe.txt").write_text("modified")
        with self.assertRaisesRegex(ValueError, "differs"):
            lab.archive_export(self.args())
        (drop / "probe.txt").write_text("evidence")
        self.assertEqual(lab.archive_export(self.args())["status"], "verified")
        self.assertEqual(lab.snapshot(self.root / "sessions/test/raw"), lab.snapshot(drop))
        self.assertTrue(drop.is_dir())

    def test_guest_stage_uses_private_loader_paths_and_exact_userdir_bytes(self):
        cases = (
            ("victoria2", "core+extender", "Loader"),
            ("victoria2", "core+extender+1966", "Loader1966"),
            ("victoria2", "core", "Shared"),
            ("victoria2", "core+1966", "Shared"),
            ("alice", "core+alice", "Shared"),
            ("alice", "core+alice+1966", "Shared"),
            ("alice", "core", "Shared"),
            ("alice", "core+1966", "Shared"),
        )
        commit = "a" * 40
        inputs = self.root / "inputs"
        inputs.mkdir()
        (inputs / "checkout.bundle").touch()
        for root in ("Loader", "Loader1966", "Shared"):
            (inputs / "games" / root).mkdir(parents=True)
        (inputs / "native/loader").mkdir(parents=True)
        (inputs / "native/loader/dinput8.dll").write_bytes(b"fixture")
        (inputs / "native/redist").mkdir()
        input_digest = lab.digest(lab.snapshot(inputs))

        for index, (engine, profile, root) in enumerate(cases + cases[:4]):
            with self.subTest(engine=engine, profile=profile):
                workspace = self.root / f"guest-{index}"
                evidence = workspace / "Evidence"
                evidence.mkdir(parents=True)
                game = workspace / "Games" / root
                user_data = workspace / "UserData" / root
                state = workspace / "State" / root
                request = dict(engine=engine, profile=profile, commit=commit,
                               baseline_sha256=input_digest)
                if index >= len(cases):
                    request["task"] = "startup"
                summary = {"phases": {}}
                phases = []

                def run(command, *, stdout, **_kwargs):
                    if command[0] == "git":
                        return CompletedProcess(command, 0)
                    phase = command[3]
                    phases.append(phase)
                    self.assertEqual(command[4:10], ["--game-root", str(game),
                                                     "--state-root", str(state),
                                                     "--profile", profile])
                    if phase == "plan":
                        plan = dict(identity={"commit": commit}, profile=profile,
                                    root=str(workspace / "Checkout"), target=str(game),
                                    state_dir=str(state / "targets" / "fixture"),
                                    blockers=[], components=[], fingerprint="plan")
                        stdout.write(json.dumps(plan).encode("utf-8"))
                    elif phase == "apply":
                        stdout.write(b'{"digest": "payload"}')
                    return CompletedProcess(command, 0)

                with patch.object(lab, "revision", return_value=commit), patch.object(
                        lab.subprocess, "run", side_effect=run):
                    lab.stage_and_deploy(request, workspace, inputs, evidence, summary)

                self.assertEqual(phases, ["plan", "apply", "verify"])
                self.assertEqual(summary["status"], "pass")
                self.assertEqual([path.name for path in (workspace / "Games").iterdir()], [root])
                self.assertEqual((game / "dinput8.dll").exists(), index >= len(cases) and root != "Shared")
                userdir = game / "userdir.txt"
                if root == "Shared":
                    self.assertFalse(userdir.exists())
                    self.assertFalse((workspace / "UserData").exists())
                else:
                    self.assertTrue(user_data.is_dir())
                    self.assertEqual(userdir.read_bytes(), str(user_data).encode("ascii"))
                self.assertFalse((inputs / "games" / root / "userdir.txt").exists())

    def test_sandbox_can_map_only_the_selected_cache_entry(self):
        inputs = self.root / "baselines/admission/input"
        inputs.mkdir(parents=True)
        (inputs / "sentinel.txt").write_text("probe")
        identity = {"profile": "core", "baseline_sha256": lab.digest(lab.snapshot(inputs))}
        key = lab.digest(identity)
        cached = self.root / "baselines/scenario-cache" / key
        payload = cached / "payload"
        payload.mkdir(parents=True)
        (payload / "scenario.bin").write_bytes(b"fixture")
        lab.save_json(cached / "receipt.json", {"identity": identity, "payload": lab.snapshot(payload)})
        with patch.object(lab, "revision", return_value="a" * 40):
            result = lab.sandbox_config(self.args(baseline="admission", commit="HEAD",
                                                  engine="alice", profile="core", vgpu=False, cache_key=key))
        self.assertEqual(result["cache_key"], key)
        config = ElementTree.parse(self.root / "sessions/test/session.wsb")
        entry = config.findall("MappedFolders/MappedFolder")[-1]
        self.assertEqual(entry.findtext("ReadOnly"), "true")
        self.assertEqual(Path(entry.findtext("HostFolder")), cached)

    def test_assembled_selection_and_header(self):
        import struct
        mod = self.root / "mod"
        mod.mkdir()
        catalog = lab.read_json(Path(lab.__file__).with_name("components_alice.json"))
        for profile, (component, mask) in lab.ASSEMBLED.items():
            entry, = [c for c in catalog["components"] if c["id"] in catalog["profiles"][profile]]
            self.assertEqual((entry["destination_dir"], entry["name"]), (component, mask))
            descriptor = mod / entry["destination_descriptor"]
            descriptor.write_text(f'name = "{mask}"')
            self.assertEqual(lab.alice_lab_mask(self.root, profile), mask)
            extra = mod / "foreign.mod"
            extra.write_text(f'name = "{mask} 2"')
            with self.assertRaisesRegex(ValueError, "exactly one"):
                lab.alice_lab_mask(self.root, profile)
            extra.unlink()
            descriptor.unlink()
            path = self.root / "scenario.bin"
            roots = f";.;./mod/{component}?ignored".encode()
            path.write_bytes(struct.pack("<II", 48, 195) + bytes(44) + struct.pack("<I", len(roots)) + roots + b"x")
            lab.scenario_header(path, self.root, profile, 195)
            with self.assertRaisesRegex(ValueError, "roots"):
                lab.scenario_header(path, self.root, next(k for k in lab.ASSEMBLED if k != profile), 195)
            with self.assertRaisesRegex(ValueError, "format"):
                lab.scenario_header(path, self.root, profile, 196)

    def test_request_pinning_and_independent_workers(self):
        inputs = self.root / "baselines/base/input"
        for name in ("checkout.bundle", "tools/Python/python.exe", "tools/Git/cmd/git.exe", "games/Shared/v2game.exe"):
            path = inputs / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()
        for name in ("common", "history", "map", "mod"):
            (inputs / "games/Shared" / name).mkdir()
        args = self.args(command="prepare", baseline="base", profile="core", workstream="lab",
                         baseline_sha256=lab.digest(lab.snapshot(inputs)), engine_revision="3.04",
                         task="deploy", commit="HEAD", fixture=None, vgpu=False)
        with patch.object(lab, "revision", return_value="a" * 40):
            first = lab.prepare(args)
            second = lab.prepare(args)
            self.assertNotEqual(first["run"], second["run"])
            self.assertEqual(first["runner_sha256"], second["runner_sha256"])
            self.assertEqual(lab.operation(self.args_for_run(first["run"]))["status"], "waiting")
            path.write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "baseline"):
                lab.prepare(args)

    def args_for_run(self, run):
        return argparse.Namespace(command="status", lab_root=self.root, run=run)

    def test_game_layout_for_each_profile(self):
        for root in set(lab.ROOTS.values()):
            game = self.root / root
            game.mkdir()
            (game / "v2game.exe").touch()
            for name in ("mod", "common", "history", "map"):
                with self.assertRaisesRegex(ValueError, name):
                    lab.check_game_root(game)
                (game / name).mkdir()
            lab.check_game_root(game)
            self.assertFalse((game / "gfx/models").exists())

    def test_changed_mounts_block_launch_before_intent(self):
        inputs = self.root / "baselines/base/input"
        inputs.mkdir(parents=True)
        with patch.object(lab, "revision", return_value="a" * 40):
            config = lab.sandbox_config(self.args(baseline="base", commit="HEAD", engine="alice",
                                                  profile="core", vgpu=False, cache_key=None))
        session = self.root / "sessions/test"
        lab.host_check(self.args(phase="before"))
        for path in (inputs, self.root / "transfer/test/request"):
            with self.subTest(path=path), patch.object(lab, "environments") as start:
                (path / "late").touch()
                with self.assertRaisesRegex(ValueError, "changed after prepare"):
                    lab.launch(session, config, session / "sandbox-start.json")
                start.assert_not_called()
                self.assertFalse((session / "launch-intent.json").exists())
                (path / "late").unlink()

    def test_packed_source_and_cache_changes_block_launch(self):
        source = self.root / "baselines/base/input"
        source.mkdir(parents=True)
        key = lab.digest(lab.snapshot(source))
        packed = self.root / "baselines/lab-packs" / key / "input"
        cache = self.root / "baselines/scenario-cache" / ("b" * 64)
        session = self.root / "sessions/test"
        for path in (session, packed, cache, self.root / "transfer/test/request"):
            path.mkdir(parents=True)
        config = dict(case="sandbox-config", baseline="base", baseline_sha256=key,
                      archive_sha256="a" * 64, cache_key=cache.name)
        lab.save_json(session / "summary.json", config)
        before = lab.host_check(self.args(phase="before"))
        lab.verify_launch_inputs(session, config, before)
        for path in (source, packed, cache):
            with self.subTest(path=path):
                (path / "late").touch()
                with self.assertRaisesRegex(ValueError, "changed after prepare"):
                    lab.verify_launch_inputs(session, config, before)
                (path / "late").unlink()

    def test_host_test_guard(self):
        with patch.object(lab.os, "name", "nt"), patch.object(lab.subprocess, "check_output") as listing:
            listing.return_value = b'"Tests_Project.EXE","100"'
            with self.assertRaisesRegex(ValueError, "Finish Alice"):
                lab.check_host_tests()
            listing.return_value = b'"other.exe","100"'
            lab.check_host_tests()

    def test_adopted_contract(self):
        self.assertEqual(lab.ADOPTED, "c11e519f0971bffe7a4127284923e575884fc7e7")
        self.assertEqual((lab.ADOPTED_SCENARIO, lab.ADOPTED_SAVE), (198, 48))
        self.assertEqual(lab.ADOPTED_MANIFEST, "45141b1c2efcc787e6cc79daaa3e943c1b7001fe6109826ed41cf94b4443fdba")
        build = dict(commit=lab.ADOPTED, formats=dict(scenario=198, save=48))
        lab.save_json(self.root / "BUILD.json", build)
        files = {"SHA256SUMS.txt": {"sha256": lab.ADOPTED_MANIFEST}}
        with self.assertRaisesRegex(ValueError, "formats"):
            lab.verify_package(self.root, files, lab.ADOPTED, 197)
        with self.assertRaisesRegex(ValueError, "Competing"):
            lab.verify_package(self.root, dict(files, **{"AliceSSE.exe": {}}), lab.ADOPTED, 198)
        build["formats"]["save"] = 47
        (self.root / "BUILD.json").write_text(json.dumps(build))
        with self.assertRaisesRegex(ValueError, "formats"):
            lab.verify_package(self.root, files, lab.ADOPTED, 198)

    def test_launch_guards_and_dispatch(self):
        session = self.root / "sessions/test"
        session.mkdir()
        xml = session / "session.wsb"
        xml.write_text("<Configuration/>")
        (self.root / "baselines/base/input").mkdir(parents=True)
        (self.root / "transfer/test/request").mkdir(parents=True)
        config = dict(run="test", case="sandbox-config", baseline="base", config_sha256=lab.digest(lab.snapshot(xml)),
                      baseline_sha256=lab.digest(lab.snapshot(self.root / "baselines/base/input")))
        lab.save_json(session / "summary.json", config)
        start = session / "sandbox-start.json"
        lab.host_check(self.args(phase="before"))
        with patch.object(lab, "environments", return_value={"busy"}), self.assertRaisesRegex(ValueError, "busy"):
            lab.launch(session, config, start)
        self.assertFalse(start.exists())
        sandbox = str(lab.uuid4())
        def simulate(cmd, **kwargs):
            if cmd[1] == "start":
                kwargs["stdout"].write(json.dumps({"Id": sandbox}).encode())
            elif cmd[1] == "connect":
                self.assertEqual(cmd[-1], sandbox)
            else:
                self.assertEqual(cmd[1:6], ["exec", "--id", sandbox, "--run-as", "ExistingLogin"])
                return CompletedProcess(cmd, 0, stdout=b'{"ExitCode":0}')
        with patch.object(lab.subprocess, "run", side_effect=simulate), patch.object(lab, "environments") as live:
            xml.write_text("changed")
            with self.assertRaisesRegex(ValueError, "configuration"):
                lab.launch(session, config, start)
            xml.write_text("<Configuration/>")
            live.return_value = set()
            lab.launch(session, config, start)
            with self.assertRaisesRegex(ValueError, "Already"):
                lab.launch(session, config, start)
            live.return_value = {sandbox}
            transfer = self.root / "transfer/test"
            (transfer / "outbox").mkdir()
            req = dict(run="test", profile="core", task="deploy", commit="a" * 40)
            lab.save_json(transfer / "request/request.json", req)
            (session / "summary.json").unlink()
            lab.save_json(session / "summary.json", dict(config, request_sha256=lab.digest(req)))
            self.assertEqual(lab.operation(self.args(command="dispatch"))["status"], "submitted")
            (transfer / "outbox/worker.log").touch()
            with self.assertRaisesRegex(ValueError, "empty outbox"):
                lab.operation(self.args(command="dispatch"))

    def test_warp_is_the_selected_driver(self):
        log = self.root / "system.log"
        log.write_text("available: d3d10warp.dll")
        with self.assertRaisesRegex(ValueError, "WARP"):
            lab.check_warp(log)
        log.write_text("[graphicssettings.cpp:229]: Graphics driver: d3d10warp.dll")
        self.assertEqual(lab.check_warp(log), "d3d10warp.dll")
        log.write_text(log.read_text() + "\nGraphics driver: other.dll")
        with self.assertRaisesRegex(ValueError, "WARP"):
            lab.check_warp(log)

    def test_empty_alice_folder_is_not_a_save(self):
        before = lab.saved_files(self.root)
        folder = self.root / "saved games/TGCAlice"
        folder.mkdir(parents=True)
        self.assertEqual(lab.saved_files(self.root), before)
        save = folder / "test.bin"
        save.write_bytes(b"fixture")
        after = lab.saved_files(self.root)
        self.assertNotEqual(after, before)
        save.write_bytes(b"changed")
        self.assertNotEqual(lab.saved_files(self.root), after)

    def test_packed_roundtrip_and_corruption(self):
        src = self.root / "source"
        for name in ("tools/Python/python.exe", "data/game", "checkout.bundle"):
            path = src / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(name)
        for name in ("mod", "gfx/models"):
            (src / "games/Shared" / name).mkdir(parents=True)
        inv = lab.snapshot(src)
        req = dict(baseline_sha256=lab.digest(inv))
        payload = lab.packed_inputs(self.root, src, inv, req)
        self.assertEqual(payload, lab.packed_inputs(self.root, src, inv, req))
        guest = self.root / "guest"
        guest.mkdir()
        self.assertEqual(lab.snapshot(lab.expand_inputs(payload, guest, req["archive_sha256"])), inv)
        (payload / "baseline.zip").write_bytes(b"partial")
        with self.assertRaisesRegex(ValueError, "Damaged"):
            lab.packed_inputs(self.root, src, inv, req)

    def test_finish_requires_complete_job_and_closes_only_its_id(self):
        session = self.root / "sessions/test"
        session.mkdir()
        sid = str(lab.uuid4())
        lab.save_json(session / "launch-intent.json", dict(run="test"))
        result = dict(status="unfinished", sandbox=sid, sandbox_live=True, partial=[])
        args = self.args(command="finish")
        with patch.object(lab.subprocess, "run") as call, patch.object(lab, "environments", return_value={"other"}), \
                patch.object(lab, "host_check") as check, patch.object(lab, "operation") as recover:
            with self.assertRaisesRegex(ValueError, "incomplete"):
                lab.finish(args, session, result)
            call.assert_not_called()
            call.return_value.stdout = b'{"ExitCode":1}'
            with self.assertRaisesRegex(ValueError, "ownership"):
                lab.finish(args, session, dict(result, status="exported"))
            self.assertFalse((session / "stop-intent.json").exists())
            call.return_value.stdout = b'{"ExitCode":0}'
            lab.finish(args, session, dict(result, status="exported"))
            self.assertEqual(call.call_args.args[0], ["wsb", "stop", "--id", sid])
            self.assertEqual(check.call_args.args[0].phase, "after")
            self.assertEqual(recover.call_args.args[0].command, "recover")

    def test_package_identity(self):
        revision = "b" * 40
        lab.save_json(self.root / "BUILD.json", dict(commit=revision, formats=dict(scenario=196)))
        for name in ("Alice.exe", "launch_alice.exe", "assets/lua/engine/a"):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()
        files = lab.snapshot(self.root)["files"]
        (self.root / "SHA256SUMS.txt").write_text("\n".join(f"{v['sha256']}  {k}" for k, v in files.items()))
        files = lab.snapshot(self.root)["files"]
        lab.verify_package(self.root, files, revision, 196)
        with self.assertRaisesRegex(ValueError, "adopted"):
            lab.verify_package(self.root, files, lab.ADOPTED, 197)
        (self.root / "Alice.exe").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "mismatch"):
            lab.verify_package(self.root, lab.snapshot(self.root)["files"], revision, 196)

    def write_deployment(self, evidence, req):
        lab.save_json(evidence / "apply.json", dict(digest="xyz", transaction_id="tx", outcome="verified",
                                                     components=[dict(id="TGCAlice")], **req))
        lab.save_json(evidence / "verify.json", dict(TGCAlice=dict(commit=req["commit"], transaction_id="tx",
                                                                  payload_digest="xyz")))

    def test_interrupted_export_and_repeatable_recovery(self):
        session = self.root / "sessions/test"
        session.mkdir()
        transfer = self.root / "transfer/test"
        out = transfer / "outbox"
        out.mkdir(parents=True)
        (transfer / "request").mkdir()
        req = dict(run="test", commit="b" * 40, profile="core+alice", task="scenario", scenario_version=195)
        lab.save_json(transfer / "request/request.json", req)
        lab.save_json(session / "summary.json", dict(request_sha256=lab.digest(req)))
        lab.save_json(out / "started.json", dict(request_sha256=lab.digest(req)))
        lab.save_json(session / "sandbox-start.json", dict(Id=str(lab.uuid4())))
        evidence = self.root / "evidence"
        evidence.mkdir()
        self.write_deployment(evidence, req)
        lab.save_json(evidence / "summary.json", dict(req, status="pass", phases=dict(plan=0, apply=0, verify=0),
                                                       manifest_sha256="xyz"))
        published = {}
        lab.publish_checkpoint(out, req, evidence, "deployment", published)
        (evidence / "scenario.bin").write_bytes(b"synthetic")
        with patch.object(lab.shutil, "copyfile", side_effect=OSError("interrupted")), self.assertRaises(OSError):
            lab.publish_checkpoint(out, req, evidence, "scenario", published)
        with self.assertRaisesRegex(ValueError, "Wrong worker"):
            lab.inspect_checkpoints(out, dict(req, commit="c" * 40))
        args = self.args(command="recover")
        with patch.object(lab.subprocess, "run") as cli, patch.object(lab, "check_host_tests"):
            cli.return_value.stdout = json.dumps({"WindowsSandboxEnvironments": [lab.read_json(session / "sandbox-start.json")]})
            with self.assertRaisesRegex(ValueError, "closure"):
                lab.operation(args)
            cli.return_value.stdout = '{"WindowsSandboxEnvironments":[]}'
            with self.assertRaises(FileNotFoundError):
                lab.operation(args)
            lab.host_check(self.args(phase="before"))
            lab.host_check(self.args(phase="after"))
            first = lab.operation(args)
            self.assertEqual(first["status"], "recoverable")
            self.assertEqual(first["partial"], ["scenario.partial"])
            self.assertEqual(first, lab.operation(args))
            self.assertFalse((session / "checkpoints/scenario.partial").exists())
            (out / "deployment/payload/apply.json").write_text("corruption")
            with self.assertRaisesRegex(ValueError, "Invalid checkpoint"):
                lab.operation(args)

    def test_worker_stops_at_last_complete_stage(self):
        for stop in ("preparation", "apply", "crash", "success"):
            with self.subTest(stop=stop):
                req = dict(task="scenario", run=stop, profile="core+alice", commit="a" * 40, scenario_version=195)
                out = self.root / stop
                out.mkdir()
                evidence = self.root / (stop + "-evidence")

                def deploy(_):
                    evidence.mkdir()
                    if stop == "preparation":
                        raise KeyboardInterrupt
                    if stop == "apply":
                        (evidence / "apply.json").write_text("{")
                        raise KeyboardInterrupt
                    self.write_deployment(evidence, req)
                    summary = dict(req, status="pass", phases=dict(plan=0, apply=0, verify=0), manifest_sha256="xyz")
                    lab.save_json(evidence / "summary.json", summary)
                    return summary

                def build(_):
                    if stop == "crash":
                        return dict(status="fail", error="crash")
                    path = evidence / "scenario.bin"
                    path.write_bytes(b"fixture")
                    result = dict(req, status="generated", header=dict(version=195), manifest_sha256="xyz",
                                  scenario=path.name, scenario_file=lab.snapshot(path)["files"][""])
                    lab.save_json(evidence / "alice-build-summary.json", result)
                    return result

                with patch.object(lab, "guest_request", return_value=req), \
                        patch.object(lab, "directory", return_value=out), \
                        patch.object(lab, "guest_deploy", side_effect=deploy), \
                        patch.object(lab, "guest_alice_build", side_effect=build), \
                        patch.object(lab, "Path", side_effect=lambda n: evidence if str(n).endswith("Evidence") else Path(n)):
                    if stop == "success":
                        lab.guest_run(None)
                    elif stop == "crash":
                        with self.assertRaisesRegex(ValueError, "crash"):
                            lab.guest_run(None)
                    else:
                        with self.assertRaises(KeyboardInterrupt):
                            lab.guest_run(None)
                result = lab.inspect_checkpoints(out, req)
                if stop == "success":
                    self.assertEqual(result["status"], "exported")
                    self.assertEqual(result["checkpoints"], ["deployment", "scenario"])
                    self.assertFalse((out / "scenario/payload/apply.json").exists())
                elif stop == "crash":
                    self.assertEqual((result["status"], result["checkpoints"]), ("failed", ["deployment"]))
                else:
                    self.assertEqual((result["status"], result["checkpoints"]), ("unfinished", []))

    def test_cache_scenario_requires_closed_archive_and_matching_manifest(self):
        session = self.root / "sessions/test"
        archive = session / "checkpoints"
        archive.mkdir(parents=True)
        request = self.root / "transfer/test/request"
        request.mkdir(parents=True)
        (self.root / "baselines/scenario-cache").mkdir()
        req = dict(run="test", commit="a" * 40, engine_revision=lab.ADOPTED, task="load", profile="core+alice",
                   scenario_version=198, package_sha256="b" * 64, engine_sha256="c" * 64, baseline_sha256="d" * 64)
        lab.save_json(request / "request.json", req)
        lab.save_json(session / "summary.json", dict(request_sha256=lab.digest(req)))
        lab.save_json(archive / "started.json", dict(request_sha256=lab.digest(req)))
        evidence = self.root / "Evidence"
        evidence.mkdir()
        self.write_deployment(evidence, req)
        apply = evidence / "apply.json"
        verify = evidence / "verify.json"
        manifest = "e" * 64
        apply.write_text(apply.read_text().replace("xyz", manifest))
        verify.write_text(verify.read_text().replace("xyz", manifest))
        lab.save_json(evidence / "summary.json", dict(req, status="pass", phases=dict(plan=0, apply=0, verify=0),
                                                       manifest_sha256=manifest))
        published = {}
        lab.publish_checkpoint(archive, req, evidence, "deployment", published)
        path = evidence / "tgc-lab-core-alice.bin"
        path.write_bytes(b"fixture")
        generated = dict(req, status="generated", header=dict(version=198, roots=[".", "mod/TGCAlice"],
                                                               checksum="f" * 64),
                         manifest_sha256=manifest, scenario=path.name, scenario_parameters=dict(auto_build=True),
                         scenario_file=lab.snapshot(path)["files"][""])
        lab.save_json(evidence / "alice-build-summary.json", generated)
        lab.publish_checkpoint(archive, req, evidence, "scenario", published)
        args = self.args()
        with self.assertRaises(FileNotFoundError):
            lab.cache_scenario(args)
        lab.save_json(session / "host-after-summary.json", dict(run="test", phase="after", status="pass"))
        stored = lab.cache_scenario(args)
        self.assertEqual(stored["status"], "stored")
        self.assertEqual(lab.cache_scenario(args)["key"], stored["key"])
        (archive / "deployment/payload/apply.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "Invalid checkpoint"):
            lab.cache_scenario(args)

    def test_assembled_cache_binds_scenario_and_revision(self):
        cache = self.root / "cache"
        cache.mkdir()
        source = self.root / "payload"
        source.mkdir()
        path = source / "scenario.bin"
        path.write_bytes(b"synthetic")
        meta = {key: "c" * 64 for key in lab.IDENTITY_FIELDS}
        meta.update(profile="core+alice", scenario_version=198, roots=[".", "mod/TGCAlice"],
                    engine_revision=lab.ADOPTED, commit="a" * 40, package_sha256="b" * 64,
                    scenario=path.name, scenario_sha256="d" * 64)
        identity = self.root / "identity.json"
        lab.save_json(identity, meta)
        args = self.args(command="scenario-store", cache=cache, identity=identity, payload=source)
        with self.assertRaisesRegex(ValueError, "different"):
            lab.scenario_cache(args)
        meta["scenario_sha256"] = lab.snapshot(path)["files"][""]["sha256"]
        identity.write_text(json.dumps(meta))
        lab.scenario_cache(args)
        args.command = "scenario-reuse"
        args.payload = self.root / "restore"
        with patch.object(lab.shutil, "copytree", side_effect=OSError("interrupted")), self.assertRaises(OSError):
            lab.scenario_cache(args)
        self.assertFalse(args.payload.exists())
        self.assertEqual(lab.scenario_cache(args)["status"], "reused")
        for change in (dict(commit="b" * 40), dict(package_sha256="a" * 64)):
            identity.write_text(json.dumps({**meta, **change}))
            self.assertEqual(lab.scenario_cache(args)["status"], "miss")

    def test_cache_miss_hit_and_hash_mismatch(self):
        folder = self.root / "payload"
        folder.mkdir()
        (folder / "scenario.bin").write_bytes(b"synthetic")
        cache = self.root / "cache"
        cache.mkdir()
        identity = self.root / "identity.json"
        metadata = {"engine_version": "1.3.0", "engine_sha256": "a" * 64,
                    "profile": "core", "manifest_sha256": "b" * 64, "baseline_sha256": "c" * 64,
                    "scenario_parameters": {"mode": "fixture"}, "scenario_checksum": "fixture-checksum"}
        lab.save_json(identity, metadata)
        restore = self.root / "restore"
        lookup = self.args(command="scenario-reuse", cache=cache, payload=restore, identity=identity)
        self.assertEqual(lab.scenario_cache(lookup)["status"], "miss")
        stored = lab.scenario_cache(self.args(command="scenario-store", cache=cache,
                                                  payload=folder, identity=identity))
        self.assertEqual(lab.scenario_cache(lookup)["status"], "reused")
        self.assertEqual(lab.snapshot(folder), lab.snapshot(restore))
        mounted = self.args(command="scenario-reuse", cache=None, entry=cache / stored["key"],
                            payload=self.root / "from-mount", identity=identity)
        self.assertEqual(lab.scenario_cache(mounted)["status"], "reused")
        identity.write_text(json.dumps({**metadata, "engine_version": "other"}))
        self.assertEqual(lab.scenario_cache(lookup)["status"], "miss")
        with self.assertRaisesRegex(ValueError, "identity mismatch"):
            lab.scenario_cache(mounted)
        identity.write_text(json.dumps(metadata))
        (cache / stored["key"] / "payload/scenario.bin").write_bytes(b"corrupted")
        with self.assertRaisesRegex(ValueError, "damaged"):
            lab.scenario_cache(lookup)
