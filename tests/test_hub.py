import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import hub
from tools import draft

ROOT = hub.ROOT


def cli(*args, success=True, cwd=ROOT):
    result = subprocess.run([sys.executable, str(ROOT / "hub.py"), *args],
                            capture_output=True, text=True, cwd=cwd, timeout=20)
    if (result.returncode == 0) != success:
        raise AssertionError(result)
    return result.stdout if success else result.stderr


class HubTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name).resolve()

    def test_catalog(self):
        cli("check")
        items = json.loads(cli("list", "campaign", "--json", cwd=self.folder))
        self.assertIn("skill/campaign-audit", [r["id"] for r in items])
        self.assertIn("campaign-audit", cli("show", "skill/campaign-audit"))
        self.assertTrue((ROOT / ".claude/skills").samefile(ROOT / ".agents/skills"))

    def test_unknown_paths(self):
        cli("show", "../private/note.md", success=False)
        cli("run", "../hub", success=False)

    def test_symlink_escape(self):
        docs = self.folder / "knowledge"
        docs.mkdir()
        (docs / "escape.md").symlink_to(ROOT / "README.md")
        with self.assertRaises(ValueError):
            hub.catalog(self.folder)

    def test_bad_manifest(self):
        plugin = self.folder / "plugins" / "demo"
        plugin.mkdir(parents=True)
        (plugin / "plugin.json").write_text('{"name":"demo","tools":{"../x":"x"}}')
        with self.assertRaises(ValueError):
            hub.catalog(self.folder)

    def test_mac_profile(self):
        with patch("hub.platform.system", return_value="Darwin"), \
                patch("hub.platform.mac_ver", return_value=("test", (), "")), \
                patch("hub.subprocess.run") as run:
            run.side_effect = [subprocess.CompletedProcess([], 0, s)
                               for s in ("Example chip", str(32 * 2**30))]
            self.assertEqual(hub.doctor()["memory_gib"], 32)

    def test_project(self):
        def plan(*extra, success=True):
            return cli("run", "project", "Shoot_01", "--parent", self.folder, *extra,
                       success=success)
        self.assertFalse(json.loads(plan())["created"])
        self.assertEqual(list(self.folder.iterdir()), [])
        self.assertTrue(json.loads(plan("--apply"))["created"])
        self.assertEqual(len(list((self.folder / "Shoot_01").iterdir())), 8)
        plan("--apply", success=False)
        cli("run", "project", "../bad", "--apply", success=False)

    def test_inventory(self):
        (self.folder / "A.MOV").write_bytes(b"example")
        (self.folder / ".ignore").touch()
        (self.folder / "linked.mov").symlink_to(self.folder / "A.MOV")
        data = json.loads(cli("run", "inventory", self.folder))
        self.assertEqual(data["extensions"], {".mov": {"count": 1, "bytes": 7}})

    @unittest.skipUnless(shutil.which("ffprobe"), "optional ffprobe unavailable")
    def test_probe_audio(self):
        file = self.folder / "clip with spaces.wav"
        with wave.open(str(file), "wb") as audio:
            audio.setparams((1, 2, 48000, 0, "NONE", ""))
            audio.writeframes(bytes(96000))
        data = json.loads(cli("run", "probe", file))
        self.assertEqual(data["streams"][0]["sample_rate"], "48000")

    def test_weighted_metrics(self):
        data = json.loads(cli("run", "metrics", "examples/ads.csv"))
        self.assertEqual(data["campaigns"]["Launch"]["purchases"], 5)
        self.assertEqual(data["total"]["roas"], 5.6667)
        self.assertEqual(data["total"]["cpa"], 15)

    def test_zero_and_invalid(self):
        file = self.folder / "ad.csv"
        header = "campaign,spend,impressions,clicks,purchases,revenue\n"
        file.write_text(header + "demo,0,0,0,0,0\n")
        self.assertIsNone(json.loads(cli("run", "metrics", file))["total"]["roas"])
        for invalid in ("", "NaN", "-5", "invalid"):
            file.write_text(header + f"demo,{invalid},0,0,0,0\n")
            self.assertIn("Invalid spend", cli("run", "metrics", file, success=False))

    def test_utm(self):
        flags = ["--source", "ig", "--medium", "paid", "--campaign", "a b"]
        url = urlsplit(cli("run", "utm", "https://example.org/?id=5&utm_source=old#go",
                           *flags).strip())
        self.assertEqual(parse_qs(url.query), {"id": ["5"], "utm_source": ["ig"],
                         "utm_medium": ["paid"], "utm_campaign": ["a b"]})
        self.assertEqual(url.fragment, "go")
        cli("run", "utm", "file:///tmp/local", *flags, success=False)

    def test_model_stub(self):
        with patch("tools.draft.http.client.HTTPConnection") as make:
            response = make.return_value.getresponse.return_value
            response.status = 200
            response.read.return_value = b'{"response":"example"}'
            self.assertEqual(draft.generate("test", "demo"), "example")
            make.assert_called_once_with("127.0.0.1", 11434, timeout=120)
            with self.assertRaises(ValueError):
                draft.generate("test:cloud", "demo")
            with self.assertRaises(ValueError):
                draft.generate("test", " ")

    def test_git_report(self):
        text = cli("run", "git-report")
        self.assertTrue(text.startswith("##"))
