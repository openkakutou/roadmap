"""Tests for versions.py. Run: python3 -m unittest roadmap/dashboard/test_versions.py
(or `python3 -m unittest` from this directory). No network: the latest tags
of each producer are injected."""
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout

import versions

TAGS = {
    "sff": ["v0.8.0", "v0.9.0", "v0.10.0", "v0.10.3"],
    "snd": ["v0.7.1", "v0.7.2"],
    "character": ["v0.30.0", "v0.31.0"],
    "stage": ["v0.24.0", "v0.25.0"],
    "web-ui-kit": ["v0.23.0", "v0.23.1", "v0.24.0"],
}


def fake_tags(producer):
    return TAGS[producer]


def write(root, relative, text):
    path = os.path.join(root, relative)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


class VersionsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        for repo in ("sff", "snd", "character", "stage", "web-ui-kit", "app"):
            os.makedirs(os.path.join(self.root, repo, ".git"))

    def tearDown(self):
        self.tmp.cleanup()

    def records(self):
        return versions.collect(self.root, fake_tags)

    def test_reads_direct_requirements_of_a_go_mod_and_skips_indirect_and_pseudo_versions(self):
        write(self.root, "app/go.mod", """module example.com/app

go 1.26

require (
\tgithub.com/openkakutou/sff v0.10.0
\tgithub.com/openkakutou/snd v0.7.2 // indirect
\tgithub.com/openkakutou/stage v0.0.0-20261201120000-abcdef123456
\tgithub.com/other/lib v1.0.0
)

require github.com/openkakutou/character v0.30.0
""")
        found = [(r["producer"], r["used"]) for r in self.records()]
        self.assertEqual(sorted(found), [("character", "v0.30.0"), ("sff", "v0.10.0")])

    def test_counts_the_releases_after_the_used_one(self):
        write(self.root, "app/go.mod", "module a\n\nrequire github.com/openkakutou/sff v0.8.0\n")
        [record] = self.records()
        self.assertEqual((record["latest"], record["behind"]), ("v0.10.3", 3))

    def test_a_pin_on_the_latest_tag_is_not_a_lag(self):
        write(self.root, "app/go.mod", "module a\n\nrequire github.com/openkakutou/stage v0.25.0\n")
        self.assertEqual(versions.lags(self.records()), [])

    def test_walks_native_and_desktop_go_mods_but_not_dependency_caches(self):
        write(self.root, "app/native/go.mod", "module a\n\nrequire github.com/openkakutou/snd v0.7.1\n")
        write(self.root, "app/.cache/go-mod/x/go.mod", "module b\n\nrequire github.com/openkakutou/snd v0.7.1\n")
        write(self.root, "app/node_modules/y/go.mod", "module c\n\nrequire github.com/openkakutou/snd v0.7.1\n")
        self.assertEqual([r["file"] for r in self.records()], ["native/go.mod"])

    def test_reads_wasm_pins_of_a_workflow_through_the_script_of_package_json(self):
        write(self.root, "app/package.json", json.dumps({
            "scripts": {
                "wasm:download": "node scripts/download-wasm.mjs",
                "wasm:download:snd": "node scripts/download-snd.mjs",
            },
        }))
        write(self.root, "app/scripts/download-wasm.mjs", 'const DEFAULT_REPO = "openkakutou/stage";\n')
        write(self.root, "app/scripts/download-snd.mjs", 'export const R = { repo: "openkakutou/snd" };\n')
        write(self.root, "app/.github/workflows/deploy-pages.yml", """env:
  SND_VERSION: v0.7.1
jobs:
  build:
    steps:
      - run: npm run wasm:download -- v0.24.0
      - run: npm run wasm:download:snd -- ${{ env.SND_VERSION }}
  visual:
    steps:
      - run: npm run wasm:download -- v0.24.0
""")
        found = sorted((r["producer"], r["used"], r["file"]) for r in self.records())
        self.assertEqual(found, [
            ("snd", "v0.7.1", ".github/workflows/deploy-pages.yml"),
            ("stage", "v0.24.0", ".github/workflows/deploy-pages.yml"),
        ])

    def test_a_repo_option_on_the_command_line_overrides_the_script_default(self):
        write(self.root, "app/package.json", json.dumps({"scripts": {"wasm:download": "node scripts/download-wasm.mjs"}}))
        write(self.root, "app/scripts/download-wasm.mjs", 'const DEFAULT_REPO = "openkakutou/character";\n')
        write(self.root, "app/.github/workflows/w.yml", """env:
  SND_WASM_VERSION: v0.7.1
steps:
  - run: npm run wasm:download -- ${{ env.SND_WASM_VERSION }} --repo openkakutou/snd --out public/wasm/snd
""")
        [record] = self.records()
        self.assertEqual((record["producer"], record["used"]), ("snd", "v0.7.1"))

    def test_reads_the_lower_bound_of_the_web_ui_kit_range(self):
        write(self.root, "app/package.json", json.dumps({
            "dependencies": {"@openkakutou/web-ui-kit": "^0.23.1"},
        }))
        [record] = self.records()
        self.assertEqual((record["producer"], record["used"], record["behind"]), ("web-ui-kit", "v0.23.1", 1))

    def test_a_frozen_desktop_build_is_listed_with_its_reason_and_is_not_a_lag(self):
        write(self.root, "app/desktop/go.mod", "module d\n\nrequire github.com/openkakutou/character v0.30.0\n")
        versions.FROZEN[("app", "desktop/")] = "desktop builds deferred (roadmap decision 047)"
        self.addCleanup(versions.FROZEN.pop, ("app", "desktop/"))
        records = self.records()
        self.assertEqual(versions.lags(records), [])
        [frozen] = versions.frozen(records)
        self.assertEqual(frozen["frozen"], "desktop builds deferred (roadmap decision 047)")
        self.assertEqual(frozen["behind"], 1)

    def test_the_command_prints_one_line_per_lag_and_nothing_when_up_to_date(self):
        write(self.root, "app/go.mod", "module a\n\nrequire (\n\tgithub.com/openkakutou/snd v0.7.1\n\tgithub.com/openkakutou/stage v0.25.0\n)\n")
        out = io.StringIO()
        with redirect_stdout(out):
            versions.main([self.root], fake_tags)
        self.assertEqual(out.getvalue(), "app: go.mod uses snd v0.7.1, latest v0.7.2 (1 release behind)\n")

        write(self.root, "app/go.mod", "module a\n\nrequire github.com/openkakutou/snd v0.7.2\n")
        out = io.StringIO()
        with redirect_stdout(out):
            versions.main([self.root], fake_tags)
        self.assertEqual(out.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
