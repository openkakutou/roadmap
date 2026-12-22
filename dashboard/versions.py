#!/usr/bin/env python3
"""Which OpenKakutou versions each repo uses, against the latest pushed tag of each producer.

Usage:
    python3 versions.py <workspace_root>

Prints one line per version left behind and nothing when everything is up to
date (frozen repos, see FROZEN, are not lags and are not printed), e.g.

    character-editor: .github/workflows/deploy-pages.yml uses snd v0.7.1, latest v0.7.2 (1 release behind)

`build_data.py` calls collect() and puts the same data in the dashboard page.

What counts as "used":
  - a direct requirement `github.com/openkakutou/<producer> vX.Y.Z` of any
    go.mod in the repo (native/ and desktop/ included; `// indirect` lines and
    pseudo-versions are skipped);
  - a version given to `npm run wasm:download...` in a workflow of the repo,
    literally or through an `env:` variable. The producer is the repo the
    npm script downloads from (read from the script file), or the value of
    a `--repo openkakutou/<producer>` option;
  - the lower bound of the `@openkakutou/web-ui-kit` range of package.json.

The latest tag of a producer is read from its remote (`git ls-remote`, so only
pushed tags count), falling back to the local tags with a warning.
"""
import json
import os
import re
import subprocess
import sys

# (repo, path prefix inside the repo) -> why a pin there is not a lag.
FROZEN = {
    ("character-editor", "desktop/"): "desktop builds deferred, roadmap decision 047",
    ("stage-editor", "desktop/"): "desktop builds deferred, roadmap decision 047",
    ("lifebar-editor", "desktop/"): "desktop builds deferred, roadmap decision 047",
}

SKIPPED_DIRS = {"node_modules", ".git", ".cache", "vendor", "dist", "testdata", "test-results"}
GO_REQUIRE = re.compile(r"^\s*(?:require\s+)?github\.com/openkakutou/([\w.-]+)\s+(v\d+\.\d+\.\d+)\s*(//.*)?$")
TAG = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")
NPM_RANGE = re.compile(r"(\d+)\.(\d+)\.(\d+)")
WASM_RUN = re.compile(r"npm run (wasm:download[\w:]*) -- (.*)")
ENV_LINE = re.compile(r"^\s+([A-Z][A-Z0-9_]*):\s*(v\d+\.\d+\.\d+)\s*$")


def tag_key(tag):
    return tuple(int(n) for n in TAG.match(tag).groups())


def latest_tags_from_git(workspace_root, producer):
    """Tags `vX.Y.Z` of a producer, sorted ascending; pushed ones when the remote answers."""
    path = os.path.join(workspace_root, producer)
    names = []
    try:
        out = subprocess.run(["git", "-C", path, "ls-remote", "--tags", "--refs", "origin"],
                             capture_output=True, text=True, timeout=30, check=True).stdout
        names = [line.split("refs/tags/", 1)[1] for line in out.splitlines() if "refs/tags/" in line]
    except Exception as err:
        print(f"warning: tags of {producer!r} read locally, remote not reachable ({err})", file=sys.stderr)
        out = subprocess.run(["git", "-C", path, "tag"], capture_output=True, text=True).stdout
        names = out.split()
    return sorted((n for n in names if TAG.match(n)), key=tag_key)


def parse_go_mod(text):
    return [(m.group(1), m.group(2)) for m in map(GO_REQUIRE.match, text.splitlines())
            if m and not (m.group(3) or "").strip().startswith("// indirect")]


def script_producers(repo_path):
    """npm script name -> producer, from the `openkakutou/<x>` found in the script file it runs."""
    try:
        with open(os.path.join(repo_path, "package.json"), encoding="utf-8") as f:
            scripts = json.load(f).get("scripts", {})
    except (OSError, ValueError):
        return {}
    result = {}
    for name, command in scripts.items():
        if not name.startswith("wasm:download"):
            continue
        m = re.search(r"node\s+(\S+)", command)
        if not m:
            continue
        try:
            with open(os.path.join(repo_path, m.group(1)), encoding="utf-8") as f:
                found = re.search(r"openkakutou/([\w.-]+)", f.read())
        except OSError:
            continue
        if found:
            result[name] = found.group(1)
    return result


def parse_workflow(text, producers_by_script):
    env = {m.group(1): m.group(2) for m in map(ENV_LINE.match, text.splitlines()) if m}
    pins = []
    for line in text.splitlines():
        m = WASM_RUN.search(line)
        if not m:
            continue
        script, args = m.groups()
        producer = producers_by_script.get(script)
        override = re.search(r"--repo\s+openkakutou/([\w.-]+)", args)
        if override:
            producer = override.group(1)
        version = re.match(r"(v\d+\.\d+\.\d+)", args)
        if version:
            used = version.group(1)
        else:
            var = re.match(r"\$\{\{\s*env\.(\w+)\s*\}\}", args)
            used = env.get(var.group(1)) if var else None
        if producer and used:
            pins.append((producer, used))
    return pins


def frozen_reason(repo, relative):
    for (frozen_repo, prefix), reason in FROZEN.items():
        if repo == frozen_repo and relative.startswith(prefix):
            return reason
    return None


def pins_of_repo(repo_path):
    """[(relative file, producer, used)] for one repo."""
    pins = []
    for directory, subdirs, files in os.walk(repo_path):
        subdirs[:] = sorted(d for d in subdirs if d not in SKIPPED_DIRS)
        for name in sorted(files):
            path = os.path.join(directory, name)
            relative = os.path.relpath(path, repo_path)
            if name == "go.mod":
                with open(path, encoding="utf-8") as f:
                    pins += [(relative, p, v) for p, v in parse_go_mod(f.read())]
    scripts = script_producers(repo_path)
    workflows = os.path.join(repo_path, ".github", "workflows")
    if os.path.isdir(workflows):
        for name in sorted(os.listdir(workflows)):
            if name.endswith((".yml", ".yaml")):
                with open(os.path.join(workflows, name), encoding="utf-8") as f:
                    found = parse_workflow(f.read(), scripts)
                pins += [(os.path.join(".github", "workflows", name), p, v) for p, v in dict.fromkeys(found)]
    try:
        with open(os.path.join(repo_path, "package.json"), encoding="utf-8") as f:
            package = json.load(f)
        for section in ("dependencies", "devDependencies"):
            declared = package.get(section, {}).get("@openkakutou/web-ui-kit")
            bound = NPM_RANGE.search(declared or "")
            if bound:
                pins.append(("package.json", "web-ui-kit", "v" + ".".join(bound.groups())))
    except (OSError, ValueError):
        pass
    return pins


def collect(workspace_root, tags_of=None):
    """Every pin of every repo: {repo, file, producer, used, latest, behind, frozen}."""
    if tags_of is None:
        tags_of = lambda producer: latest_tags_from_git(workspace_root, producer)
    repos = sorted(d for d in os.listdir(workspace_root)
                   if os.path.isdir(os.path.join(workspace_root, d, ".git")) or os.path.isdir(os.path.join(workspace_root, d, ".vibe")))
    tags = {}
    records = []
    for repo in repos:
        for relative, producer, used in pins_of_repo(os.path.join(workspace_root, repo)):
            if producer not in repos:
                print(f"warning: {repo}/{relative} uses {producer!r}, which has no checkout here; skipped", file=sys.stderr)
                continue
            if producer not in tags:
                tags[producer] = tags_of(producer)
            if not tags[producer]:
                continue
            behind = sum(1 for t in tags[producer] if tag_key(t) > tag_key(used))
            records.append({
                "repo": repo, "file": relative, "producer": producer, "used": used,
                "latest": tags[producer][-1], "behind": behind,
                "frozen": frozen_reason(repo, relative),
            })
    return records


def lags(records):
    return [r for r in records if r["behind"] > 0 and not r["frozen"]]


def frozen(records):
    return [r for r in records if r["behind"] > 0 and r["frozen"]]


def lag_line(record):
    n = record["behind"]
    return (f"{record['repo']}: {record['file']} uses {record['producer']} {record['used']}, "
            f"latest {record['latest']} ({n} release{'s' if n != 1 else ''} behind)")


def main(argv, tags_of=None):
    if len(argv) != 1:
        print(__doc__)
        return 1
    for record in lags(collect(argv[0], tags_of)):
        print(lag_line(record))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
