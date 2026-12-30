"""Local TGC lab preparation, deployment and evidence."""

import argparse
import csv
import ctypes
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import struct
import subprocess
import sys
import threading
import time
import zipfile
from ctypes import wintypes
from tempfile import TemporaryDirectory
from uuid import UUID, uuid4
from xml.etree import ElementTree

from deploy_tgc import DeploymentError, EXPECTED_ORIGIN, descriptor_values, digest, no_links, relative, snapshot, utc
from snapshot_runtime_paths import capture

PROFILES = {
    "victoria2": ("core", "core+1966", "core+extender", "core+extender+1966"),
    "alice": ("core", "core+1966", "core+alice", "core+alice+1966"),
}
ROOTS = {"core": "Shared", "core+1966": "Shared", "core+extender": "Loader",
         "core+extender+1966": "Loader1966", "core+alice": "Shared", "core+alice+1966": "Shared"}
ASSEMBLED = {"core+alice": ("TGCAlice", "TGC - Project Alice"),
             "core+alice+1966": ("TGCAlice1966", "TGC - Timeline Extension (Project Alice)")}
ADOPTED = "c11e519f0971bffe7a4127284923e575884fc7e7"
ADOPTED_MANIFEST = "45141b1c2efcc787e6cc79daaa3e943c1b7001fe6109826ed41cf94b4443fdba"
ADOPTED_SCENARIO = 198
ADOPTED_SAVE = 48
SENTINELS = {"changed.txt": b"initial content\n", "removed.txt": b"present at baseline\n"}
IDENTITY_FIELDS = ("engine_version", "engine_sha256", "profile", "manifest_sha256",
                   "baseline_sha256", "scenario_parameters", "scenario_checksum")


def read_json(path):
    return json.loads(no_links(path).read_text(encoding="utf-8-sig"))


def save_json(path, value):
    with no_links(path).open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def safe_id(value):
    require(re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", value), f"Invalid ID: {value}")
    return value


def directory(path):
    path = no_links(path).resolve(strict=True)
    require(path.is_dir(), f"Not a directory: {path}")
    return path


def new_session(lab, name):
    session = directory(lab / "sessions") / safe_id(name)
    session.mkdir()
    return session


def protected(lab, inputs=()):
    paths = read_json(lab / "baselines" / "host-protected-paths.json")
    require(isinstance(paths, dict) and paths, "Empty or invalid protected paths")
    return capture([*paths.items(), *inputs])


def changed_scopes(before, after):
    left, right = before["paths"], after["paths"]
    return sorted(key for key in left.keys() | right.keys() if left.get(key) != right.get(key))


def check_host_tests():
    if os.name != "nt":
        return
    listing = subprocess.check_output(["tasklist.exe", "/FO", "CSV", "/NH"], timeout=30)
    images = {row[0].casefold() for row in csv.reader(listing.decode(errors="replace").splitlines()) if row}
    active = images & {"tests_project.exe", "tests-debug.exe", "tests-release.exe"}
    require(not active, f"Finish Alice host tests before taking the lab snapshot: {sorted(active)}")


def host_check(args):
    if args.phase == "before":
        check_host_tests()
    lab = directory(args.lab_root)
    session = directory(lab / "sessions" / safe_id(args.run))
    mounts = []
    config = no_links(session / "summary.json")
    if config.exists():
        request = read_json(config)
        if request.get("case") == "sandbox-config":
            location = lab / "baselines" / safe_id(request["baseline"]) / "input"
            if "archive_sha256" in request:
                require(re.fullmatch("[0-9a-f]{64}", request["baseline_sha256"]), "Invalid packed key")
                location = lab / "baselines/lab-packs" / request["baseline_sha256"] / "input"
            mounts = [("lab-input", str(location)),
                      ("lab-request", str(lab / "transfer" / args.run / "request"))]
            if key := request.get("cache_key"):
                require(re.fullmatch(r"[0-9a-f]{64}", key), "Invalid cache key in session")
                mounts.append(("lab-cache-entry", str(lab / "baselines" / "scenario-cache" / key)))
    current = protected(lab, mounts)
    result = {"case": "host-check", "run": args.run, "phase": args.phase,
              "protected_scopes": len(current["paths"]), "snapshot_sha256": digest(current),
              "status": "captured", "utc": utc()}
    if args.phase == "after":
        previous = read_json(session / "host-before.json")
        changed = changed_scopes(previous, current)
        result.update(status="fail" if changed else "pass", changed_scopes=changed)
    save_json(session / f"host-{args.phase}.json", current)
    save_json(session / f"host-{args.phase}-summary.json", result)
    return result


def rebuild_smoke(args):
    lab = directory(args.lab_root)
    before = protected(lab)
    session = new_session(lab, args.run)
    summary = {"case": "rebuild-smoke", "fixture": "sentinels-v1",
               "engine": None, "profile": None, "scenario": None,
               "commit": revision(Path(__file__).resolve().parents[2], "HEAD"),
               "utc": utc(), "status": "fail"}
    try:
        fixtures = directory(lab / "fixtures")
        expected = {"kind": "directory", "dirs": [], "files": {
            name: {"size": len(data), "sha256": hashlib.sha256(data).hexdigest()}
            for name, data in SENTINELS.items()
        }}
        fixture = no_links(fixtures / "sentinels-v1")
        if not fixture.exists():
            fixture.mkdir()
            for name, data in SENTINELS.items():
                (fixture / name).write_bytes(data)
        require(snapshot(fixture) == expected, "Baseline fixture differs from sentinels-v1")
        save_json(session / "host-before.json", before)
        scratch = directory(lab / "scratch")
        with TemporaryDirectory(prefix="rebuild-", dir=scratch) as first:
            first = directory(first)
            require(first.parent == scratch, "Unexpected scratch parent")
            work = first / "work"
            shutil.copytree(fixture, work)
            require(snapshot(work) == expected, "First reconstruction differs from baseline")
            (work / "changed.txt").write_bytes(b"changed\n")
            (work / "removed.txt").unlink()
            (work / "added.txt").write_bytes(b"created\n")
            mutated = snapshot(work)
            require(set(mutated["files"]) == {"changed.txt", "added.txt"}
                    and mutated["files"]["changed.txt"] != expected["files"]["changed.txt"],
                    "Expected creation, modification and deletion")
        require(not first.exists(), "Original scratch still exists")
        with TemporaryDirectory(prefix="rebuild-", dir=scratch) as second:
            second = directory(second)
            require(second.parent == scratch, "Unexpected scratch parent")
            work = second / "work"
            shutil.copytree(fixture, work)
            restored = snapshot(work)
            require(restored == expected, "Second reconstruction differs from baseline")
        require(not second.exists(), "Reconstructed scratch still exists")
        save_json(session / "fixture-states.json",
                  {"baseline": expected, "mutated": mutated, "reconstructed": restored})
        after = protected(lab)
        save_json(session / "host-after.json", after)
        changed = changed_scopes(before, after)
        summary.update(fixture_sha256=digest(expected), protected_scopes=len(before["paths"]),
                       changed_scopes=changed)
        require(not changed, "Protected path inventory differs")
        summary["status"] = "pass"
    except (OSError, ValueError, DeploymentError) as exc:
        summary["error"] = str(exc)
    save_json(session / "summary.json", summary)
    return summary


def revision(repo, ref):
    result = subprocess.run(["git", "-C", str(repo), "rev-parse", "--verify", "--end-of-options",
                             ref + "^{commit}"], capture_output=True, text=True, check=True)
    return result.stdout.strip()


def check_profile(engine, profile):
    require(profile in PROFILES[engine], f"Unsupported profile for {engine}: {profile}")


def check_game_root(game):
    # Same installation contract as deploy_tgc. Empty mod directories matter.
    for name in ("v2game.exe", "mod", "common", "history", "map"):
        path = no_links(game / name)
        require(path.is_file() if name == "v2game.exe" else path.is_dir(),
                f"Missing required path {path}. Rebuild a new baseline preserving empty directories.")


def verify_package(game, files, revision_id, version):
    manifest = "SHA256SUMS.txt"
    fingerprint = files[manifest]["sha256"]
    build = read_json(game / "BUILD.json")
    if revision_id == ADOPTED:
        require(fingerprint == ADOPTED_MANIFEST, "Not the adopted package")
        require(version == ADOPTED_SCENARIO and build["formats"]["save"] == ADOPTED_SAVE,
                "Wrong adopted scenario/save formats")
        require(not {"alice512.exe", "alicesse.exe"}.intersection(k.casefold() for k in files),
                "Competing Alice launcher executable")
    require(build["commit"] == revision_id and build["formats"]["scenario"] == version,
            "Package build mismatch")
    indexed = set()
    for line in no_links(game / manifest).read_text(encoding="utf-8-sig").splitlines():
        if line.strip():
            expected, path = line.split(maxsplit=1)
            require(path not in indexed and files[path]["sha256"] == expected, f"Package mismatch: {path}")
            indexed.add(path)
    require({"BUILD.json", "Alice.exe", "launch_alice.exe"} <= indexed
            and any(k.startswith("assets/lua/engine/") for k in indexed)
            and all(k in indexed for k in files if k.casefold().startswith("assets/")),
            "Incomplete package or foreign assets")
    return fingerprint


def packed_inputs(lab, inputs, inventory, request):
    """Reuse an immutable transport. The expanded inventory remains authoritative."""
    root = no_links(lab / "baselines" / "lab-packs")
    root.mkdir(exist_ok=True)
    key = request["baseline_sha256"]
    entry = no_links(root / key)
    if not entry.exists():
        with TemporaryDirectory(dir=root) as tmp:
            staging = directory(tmp) / "entry"
            payload = staging / "input"
            payload.mkdir(parents=True)
            shutil.copytree(inputs / "tools/Python", payload / "tools/Python")
            with zipfile.ZipFile(payload / "baseline.zip", "x", strict_timestamps=False) as archive:
                for name in inventory["dirs"]:
                    archive.mkdir(name)
                for name in inventory["files"]:
                    archive.write(no_links(inputs / name), name)
            save_json(staging / "receipt.json", snapshot(payload))
            staging.rename(entry)
    payload = directory(entry / "input")
    packed = snapshot(payload)
    require(packed == read_json(entry / "receipt.json"), "Damaged transport")
    bootstrap = {k: v for k, v in inventory["files"].items() if k.startswith("tools/Python/")}
    require({k: v for k, v in packed["files"].items() if k != "baseline.zip"} == bootstrap
            and all((payload / k).stat().st_nlink == 1 for k in packed["files"]), "Unexpected bootstrap files")
    request["archive_sha256"] = packed["files"]["baseline.zip"]["sha256"]
    return payload


def expand_inputs(inputs, workspace, expected):
    archive = workspace / "baseline.zip"
    with no_links(archive).open("xb") as target, no_links(inputs / archive.name).open("rb") as source:
        shutil.copyfileobj(source, target, 1024 * 1024)
    require(snapshot(archive)["files"][""]["sha256"] == expected, "Transport changed")
    expanded = workspace / "Inputs"
    expanded.mkdir()
    with zipfile.ZipFile(archive) as package:
        for item in package.infolist():
            relative(item.filename.removesuffix("/"))
            require(item.compress_type == zipfile.ZIP_STORED, "Unexpected transport compression")
        package.extractall(expanded)
    return expanded


def sandbox_config(args):
    lab = directory(args.lab_root)
    check_profile(args.engine, args.profile)
    run = safe_id(args.run)
    baseline = directory(lab / "baselines" / safe_id(args.baseline))
    inputs = directory(baseline / "input")
    # Only a dedicated baseline payload crosses the boundary. Refuse links even
    # if a mapped reader or a future recursive copy could otherwise follow them.
    input_snapshot = snapshot(inputs)
    for item in input_snapshot["files"]:
        require((inputs / item).stat().st_nlink == 1, f"Hardlinked input refused: {item}")
    commit = revision(Path(__file__).resolve().parents[2], args.commit)
    request = {"run": run, "commit": commit, "engine": args.engine, "profile": args.profile,
               "baseline": args.baseline, "game": ROOTS[args.profile],
               "baseline_sha256": digest(input_snapshot)}
    if getattr(args, "command", None) == "prepare":
        require(request["baseline_sha256"] == args.baseline_sha256, "Unqualified baseline digest")
        native = args.task == "startup"
        require(not native or (args.engine == "victoria2" and not args.vgpu), "Native startup requires WARP")
        game = directory(inputs / "games" / ("Shared" if native else request["game"]))
        check_game_root(game)
        for name in ("checkout.bundle", "tools/Python/python.exe", "tools/Git/cmd/git.exe"):
            require((inputs / name).is_file(), f"Missing runtime input: {name}")
        binary = game / ("launch_alice.exe" if args.engine == "alice" else "v2game.exe")
        request.update(workstream=safe_id(args.workstream), task=args.task, fixture=args.fixture,
                       engine_sha256=input_snapshot["files"][binary.relative_to(inputs).as_posix()]["sha256"],
                       engine_revision=args.engine_revision, vgpu=args.vgpu)
        if args.engine == "alice":
            require(re.fullmatch("[0-9a-f]{40}", args.engine_revision or ""), "Expected Alice commit")
            adopted = args.engine_revision == ADOPTED
            require(args.scenario_version and (not adopted or args.scenario_version == ADOPTED_SCENARIO),
                    f"Expected scenario version ({ADOPTED_SCENARIO} for adopted Alice)")
            prefix = "games/Shared/"
            files = {k[len(prefix):]: v for k, v in input_snapshot["files"].items() if k.startswith(prefix)}
            request["package_sha256"] = verify_package(game, files, args.engine_revision, args.scenario_version)
            request.update(engine_role="adopted" if adopted else "candidate",
                           scenario_version=args.scenario_version)
        else:
            require(args.task in ("deploy", "startup") and args.engine_revision == "3.04", "Expected Victoria II 3.04")
            if native:
                require(request["engine_sha256"] == "62d48c204364dd706584777c2e2b3c7ab3c5f1dd0170872554943575d53d6648"
                        and (inputs / "native/redist").is_dir(), "Unqualified native executable or dependencies")
    if getattr(args, "packed", False):
        inputs = packed_inputs(lab, inputs, input_snapshot, request)
    cache_mount = []
    if args.cache_key:
        require(args.engine == "alice" and re.fullmatch(r"[0-9a-f]{64}", args.cache_key),
                "A lowercase SHA-256 cache key requires an Alice request")
        cached = directory(lab / "baselines" / "scenario-cache" / args.cache_key)
        receipt = read_json(cached / "receipt.json")
        identity = receipt["identity"]
        match_scenario(identity, receipt["payload"])
        require(args.profile not in ASSEMBLED or identity.get("commit") == commit,
                "Cache entry belongs to another revision")
        require(digest(identity) == args.cache_key and identity["profile"] == args.profile
                and identity["baseline_sha256"] == request["baseline_sha256"],
                "Cache entry does not match the requested baseline and profile")
        index = snapshot(cached)
        require(snapshot(cached / "payload") == receipt["payload"], "Cache payload damaged")
        require(all((cached / name).stat().st_nlink == 1 for name in index["files"]),
                "Hardlinked cache entry refused")
        cache_mount.append((cached, r"C:\TGCScenarioEntry", True))
        request["cache_key"] = args.cache_key
    transfer = no_links(directory(lab / "transfer") / run)
    require(not transfer.exists(), "Session transfer already exists")
    session = new_session(lab, run)
    transfer.mkdir()
    request_path = transfer / "request"
    outbox = transfer / "outbox"
    request_path.mkdir()
    outbox.mkdir()
    mounts = [(inputs, r"C:\TGCInput", True), (request_path, r"C:\TGCRequest", True),
              (outbox, r"C:\TGCOutbox", False), *cache_mount]
    if "task" in request:
        runner = request_path / "runner"
        runner.mkdir()
        for filename in ("runtime_lab.py", "deploy_tgc.py", "snapshot_runtime_paths.py"):
            shutil.copyfile(no_links(Path(__file__).with_name(filename)), runner / filename)
        request["runner_sha256"] = digest(snapshot(runner))
    save_json(request_path / "request.json", request)
    config = ElementTree.Element("Configuration")
    for key in ("Networking", "ClipboardRedirection", "PrinterRedirection", "AudioInput", "VideoInput"):
        ElementTree.SubElement(config, key).text = "Disable"
    ElementTree.SubElement(config, "ProtectedClient").text = "Enable"
    # Windows Sandbox CLI requires this exact element name.
    ElementTree.SubElement(config, "vGPU").text = "Enable" if args.vgpu else "Disable"
    mappings = ElementTree.SubElement(config, "MappedFolders")
    for host, guest, readonly in mounts:
        mapping = ElementTree.SubElement(mappings, "MappedFolder")
        ElementTree.SubElement(mapping, "HostFolder").text = str(host)
        ElementTree.SubElement(mapping, "SandboxFolder").text = guest
        ElementTree.SubElement(mapping, "ReadOnly").text = str(readonly).lower()
    ElementTree.indent(config)
    with (session / "session.wsb").open("xb") as stream:
        ElementTree.ElementTree(config).write(stream, encoding="utf-8", xml_declaration=True)
    summary = {**request, "case": "sandbox-config", "status": "prepared", "launched": False,
               "request_sha256": digest(request), "outbox": str(outbox), "utc": utc()}
    summary["config_sha256"] = digest(snapshot(session / "session.wsb"))
    save_json(session / "summary.json", summary)
    return summary


def guest_request():
    # The guest operator first observes the synthetic write-boundary probe.
    # This receipt records that observation; its presence cannot prove isolation.
    request = read_json(Path(r"C:\TGCRequest\request.json"))
    admission = read_json(Path(r"C:\TGC-Lab\admission.json"))
    require(admission.get("request_sha256") == digest(request) and admission.get("status") == "pass",
            "Guest write-boundary admission receipt is missing or does not match this request")
    if "runner_sha256" in request:
        require(digest(snapshot(Path(__file__).parent)) == request["runner_sha256"], "Different guest runner")
    check_profile(request["engine"], request["profile"])
    return request


def guest_deploy(_args):
    request = guest_request()
    workspace = directory(Path(r"C:\TGC-Lab"))
    inputs = directory(Path(r"C:\TGCInput"))
    evidence = workspace / "Evidence"
    evidence.mkdir()
    if "task" in request:
        shutil.copyfile(no_links(workspace / "admission.json"), evidence / "admission.json")
    summary = {**request, "case": "guest-deploy", "status": "fail", "phases": {}, "utc": utc()}
    try:
        stage_and_deploy(request, workspace, inputs, evidence, summary)
    except (OSError, ValueError, KeyError, DeploymentError, subprocess.SubprocessError) as exc:
        summary["error"] = str(exc)
    save_json(evidence / "summary.json", summary)
    return summary


def stage_and_deploy(request, workspace, inputs, evidence, summary):
    def progress(step):
        if request.get("task"):
            print(json.dumps(dict(step=step, utc=utc(), pid=os.getpid())), flush=True)

    if request.get("archive_sha256"):
        progress("unpack")
        inputs = expand_inputs(inputs, workspace, request["archive_sha256"])
    progress("baseline")
    inventory = snapshot(inputs)
    require(digest(inventory) == request["baseline_sha256"], "Guest baseline differs from request")
    if request.get("archive_sha256"):
        os.environ["PATH"] = str(inputs / "tools/Git/cmd") + ";" + os.environ["PATH"]
    progress("checkout")
    bundle = no_links(inputs / "checkout.bundle")
    repo = no_links(workspace / "Checkout")
    with (evidence / "checkout.log").open("xb") as log:
        git_commands = [
            ["clone", "--no-checkout", "-c", "core.autocrlf=false", str(bundle), str(repo)],
            ["-C", str(repo), "checkout", "--detach", request["commit"]],
            ["-C", str(repo), "remote", "set-url", "origin", EXPECTED_ORIGIN],
        ]
        require(not repo.exists(), "Guest checkout already exists")
        for command in git_commands:
            subprocess.run(["git", *command], stdout=log, stderr=subprocess.STDOUT, check=True, timeout=3600)
    require(revision(repo, "HEAD") == request["commit"], "Guest checkout revision mismatch")
    name = ROOTS[request["profile"]]
    native = request.get("task") == "startup"
    source_name = "Shared" if native else name
    source_game = directory(inputs / "games" / source_name)
    prefix = f"games/{source_name}/"
    source_snapshot = {"kind": "directory",
                       "files": {k[len(prefix):]: v for k, v in inventory["files"].items() if k.startswith(prefix)},
                       "dirs": [k[len(prefix):] for k in inventory["dirs"] if k.startswith(prefix)]}
    game = no_links(workspace / "Games" / name)
    progress("game-copy")
    shutil.copytree(source_game, game)
    progress("game-verify")
    require(snapshot(game) == source_snapshot, "Guest game copy differs from baseline")
    if native:
        redist = directory(inputs / "native/redist")
        shutil.copytree(redist, workspace / "redist")
        require(snapshot(redist) == snapshot(workspace / "redist"), "Redist copy mismatch")
        if name != "Shared":
            loader = directory(inputs / "native/loader")
            for key, entry in inventory["files"].items():
                if key.startswith("native/loader/"):
                    path = key.removeprefix("native/loader/")
                    dest = no_links(game / path)
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    require(not dest.exists(), "Loader overlaps game")
                    shutil.copyfile(no_links(loader / path), dest)
                    require(snapshot(dest)["files"][""] == entry, "Loader copy mismatch")
            require((game / "dinput8.dll").is_file(), "Loader missing")
    if name != "Shared":
        user_data = no_links(workspace / "UserData" / name)
        user_data.mkdir(parents=True)
        # Victoria II reads the entire file as the directory path.
        no_links(game / "userdir.txt").write_bytes(str(user_data).encode("ascii"))
    state = no_links(workspace / "State" / name)
    deployer = repo / "tools" / "deploy" / "deploy_tgc.py"
    target = ["--game-root", str(game), "--state-root", str(state), "--profile", request["profile"]]
    plan_path = evidence / "plan.json"
    for phase in ("plan", "apply", "verify"):
        progress(phase)
        options = ["--plan-file", str(plan_path)] if phase == "apply" else []
        with (evidence / f"{phase}.json").open("xb") as stdout, (evidence / f"{phase}.stderr").open("xb") as stderr:
            result = subprocess.run([sys.executable, "-B", str(deployer), phase, *target, *options],
                                    stdout=stdout, stderr=stderr, check=False, timeout=7200)
        summary["phases"][phase] = result.returncode
        if result.returncode:
            break
        if phase == "plan":
            plan = read_json(plan_path)
            require(plan["identity"]["commit"] == request["commit"] and plan["profile"] == request["profile"]
                    and Path(plan["root"]) == repo and Path(plan["target"]) == game
                    and Path(plan["state_dir"]).is_relative_to(state),
                    "Plan differs from the admitted source, profile or target")
            if plan["blockers"] or any(unit["adoption_required"] for unit in plan["components"]):
                summary["error"] = "Plan has blockers or requires adoption"
                break
            summary["plan_sha256"] = plan["fingerprint"]
        if phase == "apply":
            summary["manifest_sha256"] = read_json(evidence / "apply.json")["digest"]
    else:
        summary["status"] = "pass"


def guest_export(_args):
    request = guest_request()
    source = directory(Path(r"C:\TGC-Lab\Evidence"))
    target = directory(Path(r"C:\TGCOutbox")) / safe_id(request["run"])
    expected = snapshot(source)
    shutil.copytree(source, target)
    require(snapshot(target) == expected, "Export differs from guest evidence")
    save_json(target / "export-sha256.json", expected)
    return {"case": "guest-export", "status": "exported", "run": request["run"],
            "files": len(expected["files"]), "sha256": digest(expected), "utc": utc()}


def known_folder(identifier):
    require(os.name == "nt", "Windows Known Folders are required")
    folder_id = (ctypes.c_ubyte * 16).from_buffer_copy(UUID(identifier).bytes_le)
    address = ctypes.c_void_p()
    result = ctypes.windll.shell32.SHGetKnownFolderPath(
        ctypes.byref(folder_id), 0, None, ctypes.byref(address))
    try:
        require(result == 0 and address.value, f"Cannot resolve Known Folder: {identifier}")
        return no_links(Path(ctypes.wstring_at(address.value)))
    finally:
        ctypes.windll.ole32.CoTaskMemFree(address)


def alice_lab_mask(game, profile):
    if profile in ASSEMBLED:
        component, mask = ASSEMBLED[profile]
        mod = directory(game / "mod")
        descriptors = list(mod.glob("*.mod"))
        require(descriptors == [mod / (component + ".mod")], "Expected exactly one assembled descriptor")
        names = descriptor_values(no_links(descriptors[0]).read_text(encoding="utf-8-sig"), "name")
        require(names == [mask], "Wrong assembled descriptor name")
        return mask
    # Historical 1.3.0 only.
    descriptor = {"core": "TGC.mod", "core+1966": "TGC_Timeline_1966.mod"}[profile]
    names = descriptor_values(no_links(game / "mod" / descriptor).read_text(encoding="utf-8-sig"), "name")
    require(len(names) == 1, f"Expected one mod name in {descriptor}")
    return names[0]


def scenario_header(path, game, profile, version):
    with no_links(path).open("rb") as stream:
        size = int.from_bytes(stream.read(4), "little")
        require(48 <= size <= 4096, "Invalid Alice header size")
        data = stream.read(size)
        require(len(data) == size and struct.unpack_from("<I", data)[0] == version, "Wrong scenario format")
        length = int.from_bytes(stream.read(4), "little")
        require(0 < length < 32768, "Invalid root length")
        raw = stream.read(length)
        require(len(raw) == length and stream.read(1), "Truncated scenario")
    roots = [str((game / name).resolve()).casefold()
             for name in raw.decode().split("?", 1)[0].split(";") if name]
    expected = [str(game).casefold(), str(game / "mod" / ASSEMBLED[profile][0]).casefold()]
    require(roots == expected, "Wrong effective scenario roots")
    return {"version": version, "roots": roots, "checksum": data[16:48].hex()}


def guest_alice_build(_args):
    request = guest_request()
    require(request["engine"] == "alice", "The requested engine is not Alice")
    workspace = directory(Path(r"C:\TGC-Lab"))
    evidence = directory(workspace / "Evidence")
    deployment = read_json(evidence / "summary.json")
    require(deployment["status"] == "pass" and all(deployment[key] == value for key, value in request.items()),
            "A verified deployment for this request is required")
    game = directory(workspace / "Games" / ROOTS[request["profile"]])
    executable = no_links(game / "launch_alice.exe")
    documents = known_folder("FDD39AD0-238F-46AF-ADB4-6C85480369C7")
    local = known_folder("F1B32785-6FBA-4FCF-9D55-7B8E7F157091")
    filename = "tgc-lab-" + request["profile"].replace("+", "-") + ".bin"
    scenario = no_links(documents / "Project Alice" / "scenarios" / filename)
    diagnostics = no_links(local / "Project Alice" / "scenario_errors.txt")
    result = {**request, "case": "guest-alice-build", "status": "fail", "scenario": filename,
              "scenario_parameters": {"auto_build": True},
              "manifest_sha256": deployment["manifest_sha256"], "utc": utc()}
    had_diagnostics = diagnostics.exists()
    try:
        saves = no_links(documents / "Project Alice" / "saved games")
        if request["profile"] in ASSEMBLED:
            require("scenario_version" in request and (not saves.exists() or not any(saves.iterdir())),
                    "Use prepare with a clean guest for assembled Alice")
        mask = alice_lab_mask(game, request["profile"])
        result["scenario_parameters"]["mask"] = mask
        require(not scenario.exists(), "Scenario already present; check its reuse receipt")
        require(not had_diagnostics, "Guest diagnostic already present; retain it before this build")
        result["launcher"] = snapshot(executable)["files"][""]
        with (evidence / "alice-build.log").open("xb") as log:
            process = subprocess.run([str(executable), "-modsMask", mask, "-outputScenario", filename,
                                      "-autoBuild"], cwd=game, stdout=log, stderr=subprocess.STDOUT,
                                     timeout=1200, check=False)
        result["exit_code"] = process.returncode
        require(process.returncode == 0, "Alice launcher returned an error")
        result["scenario_file"] = snapshot(scenario)["files"][""]
        require(result["scenario_file"]["size"] > 0, "Alice generated an empty scenario")
        if request["profile"] in ASSEMBLED:
            result["header"] = scenario_header(scenario, game, request["profile"], request["scenario_version"])
            shutil.copyfile(scenario, evidence / filename)
            require(snapshot(evidence / filename)["files"][""] == result["scenario_file"], "Scenario copy differs")
            if saves.is_dir():
                original = snapshot(saves)
                shutil.copytree(saves, evidence / "bookmarks")
                require(snapshot(evidence / "bookmarks") == original, "Bookmark copy differs")
        result["status"] = "generated"
    except (OSError, ValueError, KeyError, DeploymentError, subprocess.TimeoutExpired) as exc:
        result["error"] = str(exc)
    if not had_diagnostics and diagnostics.is_file():
        shutil.copyfile(no_links(diagnostics), evidence / "scenario_errors.txt")
    save_json(evidence / "alice-build-summary.json", result)
    return result


def restore_alice(request, deployment, evidence):
    entry = directory(Path(r"C:\TGCScenarioEntry"))
    receipt = read_json(entry / "receipt.json")
    identity = receipt["identity"]
    require(digest(identity) == request["cache_key"] and identity["manifest_sha256"] == deployment["manifest_sha256"],
            "Cached scenario differs from deployment")
    for key in ("profile", "commit", "baseline_sha256", "engine_revision", "engine_sha256",
                "package_sha256", "scenario_version"):
        require(identity[key] == request[key], f"Wrong cached {key}")
    game = directory(Path(r"C:\TGC-Lab\Games\Shared"))
    mask = alice_lab_mask(game, request["profile"])
    require(identity["scenario_parameters"] == dict(auto_build=True, mask=mask), "Wrong cached parameters")
    source = directory(entry / "payload")
    require(snapshot(source) == receipt["payload"], "Damaged mounted cache")
    match_scenario(identity, receipt["payload"])
    name = identity["scenario"]
    require(name == "tgc-lab-" + request["profile"].replace("+", "-") + ".bin", "Wrong scenario filename")
    documents = known_folder("FDD39AD0-238F-46AF-ADB4-6C85480369C7") / "Project Alice"
    target = no_links(documents / "scenarios" / name)
    require(not target.exists() and not saved_files(documents), "Nonempty guest scenario or saves")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source / name, target)
    header = scenario_header(target, game, request["profile"], request["scenario_version"])
    info = snapshot(target)["files"][""]
    require(info == receipt["payload"]["files"][name] and header["roots"] == identity["roots"]
            and header["checksum"] == identity["scenario_checksum"], "Restored scenario mismatch")
    if (source / "bookmarks").exists():
        saves = documents / "saved games"
        shutil.copytree(source / "bookmarks", saves, dirs_exist_ok=True)
        require(snapshot(saves) == snapshot(source / "bookmarks"), "Bookmark mismatch")
    result = dict(request, status="reused", scenario=name, scenario_file=info, header=header,
                  manifest_sha256=deployment["manifest_sha256"], scenario_parameters=identity["scenario_parameters"])
    save_json(evidence / "alice-build-summary.json", result)
    return result


def saved_files(documents):
    # Alice creates empty per-mod folders on first load, even without entering a campaign.
    inventory = snapshot(documents / "saved games")
    require(inventory["kind"] in ("directory", "absent"), "Invalid save directory")
    return inventory.get("files", {})


def load_alice(request, generated, evidence):
    """Observe the initial responsive window, then close only this process."""
    game = directory(Path(r"C:\TGC-Lab\Games\Shared"))
    documents = known_folder("FDD39AD0-238F-46AF-ADB4-6C85480369C7") / "Project Alice"
    scenario = no_links(documents / "scenarios" / generated["scenario"])
    executable = no_links(game / "Alice.exe")
    saved = saved_files(documents)
    require(snapshot(scenario)["files"][""] == generated["scenario_file"], "Scenario changed before load")
    result = dict(request, status="fail", scenario_file=generated["scenario_file"],
                  manifest_sha256=generated["manifest_sha256"], binary=snapshot(executable)["files"][""])
    process = None
    window = None
    user32 = ctypes.windll.user32
    callback_type = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    user32.EnumWindows.argtypes = [callback_type, wintypes.LPARAM]
    user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
    user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    user32.GetWindowTextW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    user32.IsWindowVisible.argtypes = [wintypes.HWND]
    user32.SendMessageTimeoutW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM,
                                          wintypes.UINT, wintypes.UINT, ctypes.POINTER(ctypes.c_size_t)]
    user32.SendMessageTimeoutW.restype = wintypes.LPARAM
    user32.PostMessageW.argtypes = [wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
    dialogs = []
    try:
        with (evidence / "dumcem-load.log").open("xb") as log:
            process = subprocess.Popen([executable, scenario.name], cwd=game, stdout=log,
                                       stderr=subprocess.STDOUT)
            deadline = time.monotonic() + 150
            consecutive = 0

            @callback_type
            def scan(hwnd, _):
                nonlocal window
                pid = wintypes.DWORD()
                user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
                if pid.value == process.pid and user32.IsWindowVisible(hwnd):
                    kind, title = ctypes.create_unicode_buffer(256), ctypes.create_unicode_buffer(256)
                    user32.GetClassNameW(hwnd, kind, len(kind))
                    user32.GetWindowTextW(hwnd, title, len(title))
                    if kind.value == "project_alice_class" and title.value == "Project Alice":
                        window = hwnd
                    if kind.value == "#32770":
                        dialogs.append(title.value)
                return True

            while time.monotonic() < deadline and process.poll() is None:
                window = None
                dialogs.clear()
                user32.EnumWindows(scan, 0)
                if dialogs:
                    raise ValueError(f"Alice opened a dialog: {dialogs}")
                if window and user32.SendMessageTimeoutW(window, 0, 0, 0, 2, 1500,
                                                         ctypes.byref(ctypes.c_size_t())):
                    consecutive += 1
                    if consecutive == 2:
                        result["window_class"] = "project_alice_class"
                        result["responsive_samples"] = consecutive
                        require(user32.PostMessageW(window, 0x10, 0, 0), "Could not close Alice window")
                        result["exit_code"] = process.wait(25)
                        require(result["exit_code"] == 0, "Alice exit was not clean")
                        require(saved_files(documents) == saved, "Startup changed bookmark assets or created a save")
                        require(snapshot(scenario)["files"][""] == generated["scenario_file"], "Scenario changed during loading")
                        result["status"] = "loaded"
                        break
                else:
                    consecutive = 0
                time.sleep(2)
            else:
                raise ValueError(f"Main window did not become responsive. Exit status: {process.poll()}")
    except (OSError, ValueError, subprocess.SubprocessError) as err:
        result["error"] = str(err)
    finally:
        if process and process.poll() is None:
            process.terminate()
            process.wait(15)
        save_json(evidence / "load.json", result)
    return result


def check_warp(system_log):
    # A 64-bit PowerShell host can see only the WOW64 modules of v2game.exe.
    lines = no_links(system_log).read_text(encoding="cp1252", errors="replace").splitlines()
    drivers = [line.partition("Graphics driver:")[2].strip().lower()
               for line in lines if "Graphics driver:" in line]
    require(drivers and set(drivers) == {"d3d10warp.dll"}, "WARP not observed")
    return drivers[-1]


def native_startup(request, deployment, evidence):
    """Reuse the qualified 3.04 supplements exclusively in a disposable admitted guest."""
    workspace = directory(Path(r"C:\TGC-Lab"))
    game = directory(workspace / "Games" / request["game"])
    loader = request["game"] != "Shared"
    home = (workspace / "UserData" / request["game"] if loader else
            known_folder("FDD39AD0-238F-46AF-ADB4-6C85480369C7") / "Paradox Interactive/Victoria II")
    descriptors = {"core": ["TGC"], "core+1966": ["TGC", "TGC_Timeline_1966"],
                   "core+extender": ["TGCScriptExtender"], "core+extender+1966": ["TGCScriptExtender1966"]}[request["profile"]]
    require(sorted(p.stem for p in (game / "mod").glob("*.mod")) == descriptors, "Unexpected descriptor set")
    require(os.environ["USERNAME"] == "WDAGUtilityAccount" and not request["vgpu"], "Unqualified guest")
    redist = directory(workspace / "redist")
    result = dict(request, manifest_sha256=deployment["manifest_sha256"], descriptors=descriptors, installers={})
    with (evidence / "dependencies.log").open("xb") as log:
        subprocess.run(["expand.exe", "-F:d3dx9_41.dll", redist / "Mar2009_d3dx9_41_x86.cab", game],
                       check=True, stdout=log, stderr=subprocess.STDOUT, timeout=60)
        require((game / "d3dx9_41.dll").is_file(), "DirectX extraction failed")
        for exe, flags in (("vc2005.exe", ["/Q"]), ("vc2010.exe", ["/q", "/norestart"])):
            code = subprocess.run([redist / exe, *flags], timeout=600, stdout=log, stderr=subprocess.STDOUT).returncode
            result["installers"][exe] = code
            require(code in (0, 1638, 3010), f"{exe} failed: {code}")
    settings = ("gui={ language=l_english }\ngraphics={\n size={ x=1280 y=800 }\n refreshRate=60\n"
                " fullScreen=no\n borderless=no\n shadows=no\n multi_sampling=0\n}\nmusic_volume=0.000000\n")
    for folder in (game, home, home / descriptors[0]):
        no_links(folder).mkdir(parents=True, exist_ok=True)
        (folder / "settings.txt").write_text(settings, encoding="ascii")
    print(json.dumps(dict(step="v2game", utc=utc())), flush=True)
    proc = subprocess.Popen([game / "v2game.exe", *(f"-mod=mod/{n}.mod" for n in descriptors)], cwd=game)
    try:
        # Keep the engine at the opening screen. Record the guest desktop for review.
        probe = r"""
$ErrorActionPreference='Stop'
$p=Get-Process -Id PROCESS_ID
$until=(Get-Date).AddMinutes(6)
$n=0
while ((Get-Date) -lt $until -and !$p.HasExited) {
    Start-Sleep -Seconds 5
    $p.Refresh()
    if ($p.MainWindowHandle -and $p.Responding -and $p.MainWindowTitle -match 'Victoria') { $n++ } else { $n=0 }
    if ($n -ge 3 -and ((Get-Date)-$p.StartTime).TotalSeconds -ge 90) {

        Add-Type -AssemblyName System.Windows.Forms,System.Drawing
        $size=[Windows.Forms.Screen]::PrimaryScreen.Bounds.Size
        $bmp=New-Object Drawing.Bitmap($size.Width,$size.Height)
        $g=[Drawing.Graphics]::FromImage($bmp)
        $g.CopyFromScreen(0,0,0,0,$size)
        $bmp.Save('C:\TGC-Lab\Evidence\startup.png',[Drawing.Imaging.ImageFormat]::Png)
        $g.Dispose()
        $bmp.Dispose()
        $p.MainWindowTitle
        if (!$p.CloseMainWindow()) {throw 'Close rejected'}
        exit 0
    }
}
throw 'No responsive Victoria II window'
"""
        result["window"] = subprocess.check_output(["powershell", "-NoProfile", "-Command",
                                                    probe.replace("PROCESS_ID", str(proc.pid))],
                                                   timeout=390, text=True).strip()
        result["exit_code"] = proc.wait(45)
        require(result["exit_code"] == 0, "Unclean Victoria II exit")
    finally:
        if proc.poll() is None:
            proc.terminate()
            proc.wait(15)
        for log in (game / "the_grand_loader.log", *home.rglob("setup.log"), *home.rglob("system.log")):
            if log.is_file():
                shutil.copyfile(no_links(log), evidence / log.name)
    result["driver"] = check_warp(evidence / "system.log")
    if loader:
        log = (evidence / "the_grand_loader.log").read_text(errors="replace")
        require(all(k in log for k in ("2 plugin(s) loaded", "Victoria II Performance Patch",
                                       "Victoria II Script Extender")), "Plugin initialization missing")
    result.update(status="responsive", utc=utc())
    save_json(evidence / "startup.json", result)
    return result


def archive_export(args):
    lab = directory(args.lab_root)
    run = safe_id(args.run)
    session = directory(lab / "sessions" / run)
    if read_json(session / "host-after-summary.json")["status"] != "pass":
        raise ValueError("Host check failed; retain the drop for diagnosis")
    drop = directory(lab / "transfer" / run / "outbox" / run)
    expected = snapshot(drop)
    content = dict(expected, files={name: entry for name, entry in expected["files"].items()
                                   if name != "export-sha256.json"})
    require(content == read_json(drop / "export-sha256.json"), "Guest export differs from its receipt")
    staging = no_links(session / "raw.incomplete")
    target = no_links(session / "raw")
    require(not target.exists(), "Export already archived")
    shutil.copytree(drop, staging)
    require(snapshot(staging) == expected, "Host archive differs from export")
    staging.rename(target)
    result = {"case": "archive-export", "run": run, "status": "verified",
              "files": len(expected["files"]), "sha256": digest(expected), "utc": utc()}
    save_json(session / "archive-summary.json", result)
    return result


def match_scenario(identity, inventory):
    if identity["profile"] not in ASSEMBLED:
        return
    name = identity["scenario"]
    require(name.endswith(".bin") and "/" not in name and name in inventory["files"]
            and inventory["files"][name]["sha256"] == identity["scenario_sha256"]
            and inventory["files"][name]["size"] > 0, "Scenario missing or different")


def scenario_cache(args):
    # The identity comes from a verified deployment and an observed scenario.
    # Include companion bookmark files in the payload when the build emits them.
    identity = read_json(args.identity)
    require(all(key in identity and identity[key] for key in IDENTITY_FIELDS),
            "Incomplete scenario identity")
    for key in ("engine_sha256", "manifest_sha256", "baseline_sha256"):
        require(re.fullmatch(r"[0-9a-f]{64}", identity[key]), f"Invalid SHA-256: {key}")
    check_profile("alice", identity["profile"])
    key = digest(identity)
    cache = no_links(directory(args.cache) / key) if args.cache is not None else directory(args.entry)
    payload = no_links(args.payload).resolve()
    require(not payload.is_relative_to(cache) and not cache.is_relative_to(payload),
            "Scenario payload and cache overlap")
    result = {"case": args.command, "key": key}
    if identity["profile"] in ASSEMBLED:
        require(all(identity.get(k) for k in ("scenario_version", "roots", "scenario"))
                and all(re.fullmatch("[0-9a-f]{40}", identity.get(k, "")) for k in ("engine_revision", "commit"))
                and all(re.fullmatch("[0-9a-f]{64}", identity.get(k, "")) for k in
                        ("package_sha256", "scenario_sha256", "scenario_checksum")),
                "Incomplete assembled scenario identity")
    if args.command == "scenario-store":
        source = directory(payload)
        expected = snapshot(source)
        require(expected["files"], "Scenario payload is empty")
        match_scenario(identity, expected)
        require(not cache.exists(), "Scenario identity already cached")
        with TemporaryDirectory(prefix="scenario-", dir=cache.parent) as temporary:
            temporary = directory(temporary)
            require(temporary.parent == cache.parent, "Unexpected cache staging parent")
            staging = temporary / "entry"
            staging.mkdir()
            shutil.copytree(source, staging / "payload")
            require(snapshot(staging / "payload") == expected, "Scenario cache copy differs from source")
            save_json(staging / "receipt.json", {"identity": identity, "payload": expected})
            staging.rename(cache)
        return {**result, "status": "stored"}
    if not cache.exists():
        return {**result, "status": "miss"}
    receipt = read_json(cache / "receipt.json")
    require(receipt["identity"] == identity, "Scenario cache identity mismatch")
    source = directory(cache / "payload")
    require(receipt["payload"]["files"] and snapshot(source) == receipt["payload"], "Scenario cache payload damaged")
    match_scenario(identity, receipt["payload"])
    require(not payload.exists(), "Restore target exists")
    payload.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="restore-", dir=payload.parent) as temp:
        staging = directory(temp) / "payload"
        shutil.copytree(source, staging)
        require(snapshot(staging) == receipt["payload"], "Restored scenario payload differs")
        staging.rename(payload)
    return {**result, "status": "reused"}


def cache_scenario(args):
    """Promote only a reviewed generation from a closed, archived session."""
    lab = directory(args.lab_root)
    run = safe_id(args.run)
    session = directory(lab / "sessions" / run)
    archive = directory(session / "checkpoints")
    after = read_json(session / "host-after-summary.json")
    request = read_json(lab / "transfer" / run / "request/request.json")
    require(after["run"] == request["run"] == run and after["status"] == "pass"
            and after["phase"] == "after" and request["profile"] in ASSEMBLED
            and not request.get("cache_key") and read_json(session / "summary.json")["request_sha256"] == digest(request),
            "Expected closed generation request")
    require("scenario" in inspect_checkpoints(archive, request)["checkpoints"], "No verified generation")
    source = directory(archive / "scenario/payload")
    report = read_json(source / "alice-build-summary.json")
    name = report["scenario"]
    require(name == "tgc-lab-" + request["profile"].replace("+", "-") + ".bin", "Wrong scenario name")
    identity = {k: report[k] for k in ("commit", "profile", "engine_revision", "engine_sha256",
                                      "package_sha256", "manifest_sha256", "baseline_sha256",
                                      "scenario_parameters", "scenario_version", "scenario")}
    identity.update(engine_version=request["engine_revision"], roots=report["header"]["roots"],
                    scenario_checksum=report["header"]["checksum"], scenario_sha256=report["scenario_file"]["sha256"])
    cache = directory(lab / "baselines/scenario-cache")
    key = digest(identity)
    expected = {name: report["scenario_file"]}
    expected.update({k: v for k, v in read_json(source.parent / "receipt.json")["files"].items()
                     if k.startswith("bookmarks/")})
    if (cache / key).exists():
        receipt = read_json(cache / key / "receipt.json")
        require(receipt["identity"] == identity and receipt["payload"]["files"] == expected
                and snapshot(cache / key / "payload") == receipt["payload"], "Conflicting cache entry")
        return dict(status="present", key=key)
    with TemporaryDirectory(dir=session) as tmp:
        folder = directory(tmp)
        payload = folder / "payload"
        payload.mkdir()
        shutil.copyfile(no_links(source / name), payload / name)
        if (source / "bookmarks").exists():
            shutil.copytree(source / "bookmarks", payload / "bookmarks")
        require(snapshot(payload)["files"] == expected, "Scenario staging mismatch")
        save_json(folder / "identity.json", identity)
        return scenario_cache(argparse.Namespace(command="scenario-store", identity=folder / "identity.json",
                                                 cache=cache, payload=payload))


def prepare(args):
    args.run = safe_id(args.workstream)[:24] + "-" + uuid4().hex
    args.engine = "alice" if args.profile in ASSEMBLED else "victoria2"
    args.cache_key = getattr(args, "cache_key", None)
    require(not args.cache_key or (args.engine == "alice" and args.task == "load"), "Cache requires Alice load")
    result = sandbox_config(args)
    host_check(argparse.Namespace(**vars(args), phase="before"))
    return dict(result, next="Inspect session.wsb, start and admit guest")


def publish_checkpoint(outbox, request, evidence, phase, published, error=None):
    """Single writer. Each immutable delta has its own commit marker (directory rename)."""
    staging = no_links(outbox / (phase + ".partial"))
    staging.mkdir()
    payload = staging / "payload"
    payload.mkdir()
    files = snapshot(evidence)["files"]
    require(all(files.get(k) == v for k, v in published.items()), "Published evidence changed")
    delta = {k: v for k, v in files.items() if k not in published}
    require(shutil.disk_usage(outbox).free > sum(v["size"] for v in delta.values()) + 64 * 1024**2,
            "Insufficient outbox capacity")
    for name in delta:
        target = payload / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(no_links(evidence / name), target)
    require(snapshot(payload)["files"] == delta, "Checkpoint copy differs")
    receipt = dict(phase=phase, request_sha256=digest(request), files=delta,
                   previous=digest(published), utc=utc(), pid=os.getpid(), error=error)
    save_json(staging / "receipt.json", receipt)
    staging.rename(outbox / phase)
    published.update(delta)


def guest_admit(args):
    """Repeat the LAB fixture probes after the operator reviews the desktop and mounts."""
    request = read_json(Path(r"C:\TGCRequest\request.json"))
    require(request["run"] == safe_id(args.run) and os.environ["USERNAME"] == "WDAGUtilityAccount",
            "Wrong guest session")
    home = directory(Path(os.environ["USERPROFILE"]))
    require(home == Path(r"C:\Users\WDAGUtilityAccount") and not Path(args.host_profile).exists(),
            "Profile boundary failed")
    for folder in (known_folder("FDD39AD0-238F-46AF-ADB4-6C85480369C7"),
                   *(Path(os.environ[k]) for k in ("TEMP", "LOCALAPPDATA", "APPDATA"))):
        require(directory(folder).is_relative_to(home), "Redirected guest data")
    probe_name = "baseline.zip" if "archive_sha256" in request else "checkout.bundle"
    probes = [Path(r"C:\TGCInput") / probe_name, Path(r"C:\TGCRequest\request.json")]
    if request.get("cache_key"):
        probes.append(Path(r"C:\TGCScenarioEntry\receipt.json"))
    for target in probes:
        for path, mode in ((target, "r+b"), (target.parent / "lab-probe", "xb")):
            try:
                with path.open(mode):
                    raise ValueError(f"Writable input: {path}")
            except PermissionError:
                pass
    video = subprocess.check_output(["powershell", "-NoProfile", "-Command",
                                     "Get-CimInstance Win32_VideoController | Select-Object Name,DriverVersion | ConvertTo-Json"],
                                    timeout=45, text=True)
    require(bool(re.search("NVIDIA|Radeon", video, re.I)) == request["vgpu"] and "Microsoft" in video,
            f"Review guest graphics: {video}")
    workspace = no_links(Path(r"C:\TGC-Lab"))
    workspace.mkdir()
    with TemporaryDirectory(dir=directory(Path(r"C:\TGCOutbox"))) as tmp:
        (directory(tmp) / "probe").write_bytes(b"probe")
    receipt = dict(status="pass", request_sha256=digest(request), video=json.loads(video),
                   identity=subprocess.check_output(["whoami", "/user"], text=True), utc=utc())
    save_json(workspace / "admission.json", receipt)
    return receipt


def guest_start(_args):
    """Called under ExistingLogin after admission. Do not retain console/pipe handles."""
    request = guest_request()
    require(request.get("task") in ("deploy", "scenario", "load", "startup"), "Not a prepared operation")
    outbox = directory(Path(r"C:\TGCOutbox"))
    env = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL="NUL")
    env["PATH"] = r"C:\TGCInput\tools\Git\cmd;" + env["PATH"]
    with (outbox / "worker.log").open("xb") as log:
        process = subprocess.Popen([sys.executable, "-B", str(Path(__file__).resolve()), "guest-run"],
                                   env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                                   creationflags=subprocess.CREATE_NO_WINDOW)
    return dict(status="submitted", run=request["run"], pid=process.pid)


def heartbeat(done):
    # Liveness only. No inference about progress inside the engine.
    while not done.wait(60):
        print(json.dumps(dict(heartbeat=utc(), pid=os.getpid())), flush=True)


def guest_run(args):
    request = guest_request()
    require(request.get("task") in ("deploy", "scenario", "load", "startup"), "Use prepare before guest-run")
    outbox = directory(Path(r"C:\TGCOutbox"))
    evidence = no_links(Path(r"C:\TGC-Lab\Evidence"))
    require(not evidence.exists(), "Use a fresh guest")
    save_json(outbox / "started.json", dict(request_sha256=digest(request), pid=os.getpid(), utc=utc()))
    published = {}
    done = threading.Event()
    threading.Thread(target=heartbeat, args=(done,), daemon=True).start()
    try:
        result = guest_deploy(args)
        require(result["status"] == "pass", result.get("error", "Deployment failed"))
        print(json.dumps(dict(step="deployment-export", utc=utc())), flush=True)
        publish_checkpoint(outbox, request, evidence, "deployment", published)
        if request["task"] == "startup":
            result = native_startup(request, result, evidence)
            publish_checkpoint(outbox, request, evidence, "startup", published)
        if request["task"] in ("scenario", "load"):
            print(json.dumps(dict(step="scenario", utc=utc())), flush=True)
            if request.get("cache_key"):
                result = restore_alice(request, result, evidence)
            else:
                result = guest_alice_build(args)
                require(result["status"] == "generated", result.get("error", "Scenario failed"))
            publish_checkpoint(outbox, request, evidence, "scenario", published)
            if request["task"] == "load":
                print(json.dumps(dict(step="load", utc=utc())), flush=True)
                result = load_alice(request, result, evidence)
                require(result["status"] == "loaded", result.get("error", "Load failed"))
                publish_checkpoint(outbox, request, evidence, "load", published)
    except (ValueError, KeyError, OSError, DeploymentError, subprocess.SubprocessError) as exc:
        if evidence.is_dir():
            publish_checkpoint(outbox, request, evidence, "failure", published, str(exc))
        raise
    finally:
        done.set()
    return result


def check_deployment(payload, request, summary):
    applied = read_json(payload / "apply.json")
    verified = read_json(payload / "verify.json")
    expected = {"commit": request["commit"], "transaction_id": applied["transaction_id"],
                "payload_digest": summary["manifest_sha256"]}
    components = {item["id"] for item in applied["components"]}
    require(summary["status"] == "pass" and summary["phases"] == dict(plan=0, apply=0, verify=0)
            and applied["digest"] == summary["manifest_sha256"] and applied["outcome"] == "verified"
            and applied["commit"] == request["commit"] and applied["profile"] == request["profile"]
            and components and verified == {key: expected for key in components}, "Unverified deployment")
    if request["profile"] in ASSEMBLED:
        require(components == {ASSEMBLED[request["profile"]][0]}, "Wrong assembled component")


def inspect_checkpoints(outbox, request):
    require(read_json(outbox / "started.json")["request_sha256"] == digest(request), "Wrong worker")
    files, phases = {}, []
    steps = ["deployment"] + (["scenario"] if request["task"] in ("scenario", "load") else [])
    if request["task"] in ("load", "startup"):
        steps.append(request["task"])
    for phase in steps + ["failure"]:
        folder = no_links(outbox / phase)
        if not folder.exists():
            continue
        receipt = read_json(folder / "receipt.json")
        payload = directory(folder / "payload")
        actual = snapshot(payload)["files"]
        require(receipt["phase"] == phase and receipt["request_sha256"] == digest(request)
                and receipt["previous"] == digest(files) and not files.keys() & actual.keys()
                and receipt["files"] == actual, "Invalid checkpoint chain or payload")
        require(all((payload / name).stat().st_nlink == 1 for name in actual), "Hardlinked evidence")
        if phase == "failure":
            return dict(status="failed", checkpoints=phases, error=receipt["error"],
                        sha256=digest({**files, **actual}), next="Inspect failure")
        require(phase == steps[len(phases)], "Missing previous checkpoint")
        report = {"deployment": "summary.json", "scenario": "alice-build-summary.json", "load": "load.json", "startup": "startup.json"}
        summary = read_json(payload / report[phase])
        require(all(summary[k] == v for k, v in request.items()), "Wrong evidence attribution")
        if phase == "deployment":
            check_deployment(payload, request, summary)
            manifest = summary["manifest_sha256"]
        elif phase == "startup":
            require(summary["status"] == "responsive" and summary["exit_code"] == 0
                    and summary["manifest_sha256"] == manifest and actual["startup.png"]["size"],
                    "Unverified startup")
            check_warp(payload / "system.log")
        elif phase == "load":
            require(summary["status"] == "loaded" and summary["exit_code"] == 0
                    and summary["responsive_samples"] >= 2 and summary["scenario_file"] == generated_file
                    and summary["manifest_sha256"] == manifest, "Unverified load")
        else:
            generated_file = summary["scenario_file"]
            if request.get("cache_key"):
                require(summary["status"] == "reused", "Cache receipt missing")
            else:
                require(summary["status"] == "generated" and actual[summary["scenario"]] == generated_file,
                        "Generated payload missing")
            require(summary["manifest_sha256"] == manifest
                    and summary["header"]["version"] == request["scenario_version"], "Unverified scenario")
        phases.append(phase)
        files.update(actual)
    return dict(status="exported" if phases == steps else "unfinished", checkpoints=phases,
                files=len(files), sha256=digest(files), next="Check guest and host closure")


def environments():
    listing = subprocess.run(["wsb", "list", "--raw"], capture_output=True, check=True, timeout=30)
    entries = json.loads(listing.stdout)["WindowsSandboxEnvironments"]
    require(isinstance(entries, list), "Invalid Windows Sandbox list")
    return {str(UUID(item["Id"])) for item in entries}


def verify_launch_inputs(session, config, before):
    original = read_json(session / "host-before.json")
    require(digest(original) == before["snapshot_sha256"], "Host inventory changed")
    labels = ["lab-input", "lab-request"]
    if config.get("cache_key"):
        labels.append("lab-cache-entry")
    for label in labels:
        entry = original["paths"][label]
        root = directory(Path(entry["path"]))
        current = snapshot(root)
        if label == "lab-input" and "archive_sha256" not in config:
            require(digest(current) == config["baseline_sha256"], "Baseline changed after prepare. Use a new run.")
        require(current == entry["contents"] and all((root / k).stat().st_nlink == 1 for k in current["files"]),
                f"{label} changed after prepare. Preserve this request and prepare a fresh run.")
    if "archive_sha256" in config:
        # The original tree is not mounted when using ZIP transport.
        raw = session.parents[1] / "baselines" / safe_id(config["baseline"]) / "input"
        require(digest(snapshot(directory(raw))) == config["baseline_sha256"],
                "Packed baseline source changed after prepare. Use a new baseline and run.")


def launch(session, config, start):
    require(not start.exists() and not (session / "host-after.json").exists(), "Already launched or closed")
    xml = no_links(session / "session.wsb")
    require(digest(snapshot(xml)) == config["config_sha256"], "Sandbox configuration changed")
    before = read_json(session / "host-before-summary.json")
    require(before["status"] == "captured" and before["run"] == config["run"], "Missing host inventory")
    verify_launch_inputs(session, config, before)
    # Exclusive per request, never retry a start of uncertain outcome.
    require(not environments(), "Sandbox busy; defer launch")
    save_json(session / "launch-intent.json", dict(utc=utc(), run=config["run"]))
    cmd = ["wsb", "start", "--config", xml.read_text(encoding="utf-8"), "--raw"]
    with start.open("xb") as stream:
        subprocess.run(cmd, stdout=stream, check=True, timeout=180)
    sandbox_id = str(UUID(read_json(start)["Id"]))
    subprocess.run(["wsb", "connect", "--id", sandbox_id], check=True, timeout=120)
    return dict(status="admission-required", run=config["run"], sandbox=sandbox_id)


def execute_guest(sandbox_id, action):
    command = r"C:\TGCInput\tools\Python\python.exe -B C:\TGCRequest\runner\runtime_lab.py " + action
    execution = subprocess.run(["wsb", "exec", "--id", sandbox_id, "--run-as", "ExistingLogin",
                                "-c", command, "--raw"], capture_output=True, check=True, timeout=120)
    require(json.loads(execution.stdout)["ExitCode"] == 0, f"Guest command failed: {action.split()[0]}")


def finish(args, session, result):
    """Only close a completed operation. Interrupted guests require deliberate review."""
    require(result["status"] == "exported" and not result["partial"], "Inspect incomplete operation")
    require("sandbox_live" in result and read_json(session / "launch-intent.json")["run"] == args.run,
            "Missing launch record")
    if result["sandbox_live"]:
        sandbox_id = str(UUID(result["sandbox"]))
        command = r'findstr.exe /L /C:"' + safe_id(args.run) + r'" C:\TGCRequest\request.json'
        proof = subprocess.run(["wsb", "exec", "--id", sandbox_id, "--run-as", "ExistingLogin",
                                "-c", command, "--raw"], capture_output=True, check=True, timeout=60)
        require(json.loads(proof.stdout)["ExitCode"] == 0, "Guest ownership not confirmed")
        save_json(session / "stop-intent.json", dict(utc=utc(), sandbox=sandbox_id))
        subprocess.run(["wsb", "stop", "--id", sandbox_id], check=True, timeout=180)
        remaining = environments()
        require(sandbox_id not in remaining, "Guest still present")
        save_json(session / "stopped.json", dict(utc=utc(), sandbox=sandbox_id, remaining=sorted(remaining)))
    if not (session / "host-after-summary.json").exists():
        host_check(argparse.Namespace(**vars(args), phase="after"))
    return operation(argparse.Namespace(**{**vars(args), "command": "recover"}))


def operation(args):
    lab = directory(args.lab_root)
    run = safe_id(args.run)
    session = directory(lab / "sessions" / run)
    transfer = directory(lab / "transfer" / run)
    request = read_json(transfer / "request/request.json")
    config = read_json(session / "summary.json")
    require(request["run"] == run and digest(request) == config["request_sha256"], "Wrong request")
    outbox = directory(transfer / "outbox")
    start = no_links(session / "sandbox-start.json")
    if args.command == "launch":
        require(request.get("task") in ("deploy", "scenario", "load", "startup") and config["run"] == run, "Use prepare")
        import msvcrt
        with no_links(lab / "launch.lock").open("a+b") as lock:
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            return launch(session, config, start)
    result = dict(run=run, profile=request["profile"], commit=request["commit"],
                  sandbox=read_json(start)["Id"] if start.exists() else None,
                  partial=[item.name for item in outbox.glob("*.partial")])
    if start.exists():
        sandbox_id = str(UUID(result["sandbox"]))
        result["sandbox_live"] = sandbox_id in environments()
    if args.command == "dispatch":
        require(result.get("sandbox_live") and "task" in request and not any(outbox.iterdir()),
                "Expected admitted live guest and empty outbox")
        if getattr(args, "admit", False):
            profile = os.environ["USERPROFILE"]
            require(re.fullmatch(r"[a-zA-Z]:\\Users\\[\w .-]+", profile), "Inspect host profile manually")
            execute_guest(sandbox_id, f'guest-admit --run {run} --host-profile "{profile}"')
        execute_guest(sandbox_id, "guest-start")
        return dict(result, status="submitted", next="Check status and worker.log")
    log = no_links(outbox / "worker.log")
    if log.exists():
        result["log_mtime_ns"] = log.stat().st_mtime_ns
    if not (outbox / "started.json").exists():
        require(args.command == "status", "No worker checkpoint available")
        state = "interrupted" if result.get("sandbox_live") is False else "waiting"
        return dict(result, status=state, next="Check admission and worker")
    observed = inspect_checkpoints(outbox, request)
    result.update(worker=read_json(outbox / "started.json"), **observed)
    if result["status"] == "unfinished" and result.get("sandbox_live") is False:
        result.update(status="recoverable" if result["checkpoints"] else "interrupted",
                      next="Check host closure, recover completed stages, restart in fresh guest")
    if args.command == "status":
        if result["status"] == "unfinished" and result.get("sandbox_live"):
            result["next"] = "Read worker.log; wait for checkpoint or diagnose stalled phase"
        return result
    if args.command == "finish":
        return finish(args, session, result)
    require(result.get("sandbox_live") is False, "Confirm sandbox closure before recovery")
    after = read_json(session / "host-after-summary.json")
    require(after["status"] == "pass" and after["run"] == run and after["phase"] == "after",
            "Successful host closure check required")
    require(result["checkpoints"] or result["status"] == "failed", "No completed checkpoint")
    archive = no_links(session / "checkpoints")
    if not archive.exists():
        with TemporaryDirectory(dir=session) as tmp:
            staging = directory(tmp) / "checkpoints"
            staging.mkdir()
            shutil.copyfile(no_links(outbox / "started.json"), staging / "started.json")
            for phase in result["checkpoints"] + (["failure"] if result["status"] == "failed" else []):
                source = directory(outbox / phase)
                require({p.name for p in source.iterdir()} == {"payload", "receipt.json"},
                        "Unexpected checkpoint content")
                shutil.copytree(source, staging / phase)
            require(inspect_checkpoints(staging, request) == observed,
                    "Archive verification failed")
            staging.rename(archive)
    else:
        require(inspect_checkpoints(archive, request) == observed, "Archive differs")
    return dict(result, archived=True, next="Review evidence before reuse")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name, runner in (("rebuild-smoke", rebuild_smoke), ("sandbox-config", sandbox_config),
                         ("host-check", host_check), ("archive-export", archive_export)):
        command = commands.add_parser(name)
        command.add_argument("--lab-root", required=True, type=Path)
        command.add_argument("--run", required=True)
        command.set_defaults(runner=runner)
    config = commands.choices["sandbox-config"]
    config.add_argument("--baseline", required=True)
    config.add_argument("--commit", required=True)
    config.add_argument("--engine", required=True, choices=PROFILES)
    config.add_argument("--profile", required=True)
    config.add_argument("--vgpu", action="store_true")
    config.add_argument("--cache-key")
    commands.choices["host-check"].add_argument("--phase", choices=("before", "after"), required=True)
    commands.add_parser("guest-deploy").set_defaults(runner=guest_deploy)
    commands.add_parser("guest-export").set_defaults(runner=guest_export)
    commands.add_parser("guest-alice-build").set_defaults(runner=guest_alice_build)
    for name in ("scenario-store", "scenario-reuse"):
        command = commands.add_parser(name)
        command.add_argument("--identity", type=Path, required=True)
        if name == "scenario-reuse":
            source = command.add_mutually_exclusive_group(required=True)
            source.add_argument("--cache", type=Path)
            source.add_argument("--entry", type=Path)
        else:
            command.add_argument("--cache", type=Path, required=True)
        command.add_argument("--payload", type=Path, required=True)
        command.set_defaults(runner=scenario_cache)
    job = commands.add_parser("prepare")
    job.add_argument("--lab-root", type=Path, required=True)
    job.add_argument("--workstream", required=True)
    job.add_argument("--commit", default="HEAD")
    job.add_argument("--profile", choices=ROOTS, required=True)
    job.add_argument("--baseline", required=True)
    job.add_argument("--baseline-sha256", required=True)
    job.add_argument("--engine-revision", default="3.04")
    job.add_argument("--scenario-version", type=int)
    job.add_argument("--task", choices=("deploy", "scenario", "load", "startup"), default="deploy")
    job.add_argument("--fixture", help="Provenance label only, no campaign interaction")
    job.add_argument("--vgpu", action="store_true")
    job.add_argument("--packed", action="store_true")
    job.add_argument("--cache-key")
    job.set_defaults(runner=prepare)
    admission = commands.add_parser("guest-admit")
    admission.add_argument("--run", required=True)
    admission.add_argument("--host-profile", required=True)
    admission.set_defaults(runner=guest_admit)
    commands.add_parser("guest-start").set_defaults(runner=guest_start)
    commands.add_parser("guest-run").set_defaults(runner=guest_run)
    for name in ("launch", "dispatch", "status", "finish", "recover", "cache-scenario"):
        job = commands.add_parser(name)
        job.add_argument("--lab-root", type=Path, required=True)
        job.add_argument("--run", required=True)
        if name == "dispatch":
            job.add_argument("--admit", action="store_true", help="Run standard guest probes after inspecting console and mounts")
        job.set_defaults(runner=cache_scenario if name == "cache-scenario" else operation)
    args = parser.parse_args()
    try:
        summary = args.runner(args)
    except (ValueError, OSError, KeyError, TypeError, DeploymentError, subprocess.SubprocessError) as exc:
        print(json.dumps({"case": args.command, "status": "fail", "error": str(exc)}))
        return 1
    print(json.dumps(summary, sort_keys=True))
    return {"fail": 1, "failed": 1, "miss": 2}.get(summary["status"], 0)


if __name__ == "__main__":
    sys.exit(main())
