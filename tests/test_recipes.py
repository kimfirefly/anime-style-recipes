"""Standard-library tests for the anime-style-recipes repository."""

from __future__ import annotations

import csv
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLI = ROOT / "style_mixer.py"
DATA_FILE = ROOT / "data" / "styles.json"
INDEX_FILE = ROOT / "INDEX.csv"

EXPECTED_SKILLS = [
    "abstract-expressionist-illustration",
    "absurdist-illustration",
    "ai-guohua-style",
    "ai-picture-book-illustration",
    "art-nouveau-illustration",
    "cel-gits-citypop-illustration",
    "chibi-cute-character-illustration",
    "christmas-illustration",
    "conceptual-art-illustration",
    "cubist-illustration",
    "dada-illustration",
    "expressionist-illustration",
    "fauvist-illustration",
    "flora-illustration",
    "genshin-illustration",
    "halloween-illustration",
    "inun-mura-illustration",
    "marionette-puppet-illustration",
    "millennium-eva-illustration",
    "pixel-minecraft-8bit-illustration",
    "pop-art-illustration",
    "postmodern-illustration",
    "rubber-hose-animation-illustration",
    "shoujo-manga-illustration",
    "soviet-constructivist-illustration",
    "soviet-treasure-island-illustration",
    "surrealist-illustration",
    "taisho-romance-illustration",
    "ukiyo-e-japanese-painting-illustration",
    "van-gogh-impressionist-illustration",
    "y2k-internet-illustration",
]

FORBIDDEN_TOKENS = ["".join(parts) for parts in [
    ("kimi", " work"),
    ("jq", "183"),
    ("fox", "mail"),
    ("Moko", "King"),
    ("mc", "ode"),
    ("conn", "ector__"),
    ("ai手", "书研究"),
    ("ai生", "图研究"),
    ("can", "on_ema"),
    ("can", "on"),
    ("26", "族完整"),
    ("深海", "群聊"),
    ("雪", "团"),
    ("望", "舒"),
    ("珊", "瑚"),
    ("鱼", "鱼"),
    ("泡", "泡"),
    ("艾", "玛"),
    ("樱", "羽"),
    ("听", "澜"),
    ("墨", "鱼"),
    ("文", "鳐"),
    ("主", "上"),
    ("/work", "space"),
    (".mini", "max"),
]]

CHAR_NAME_TOKENS = ["艾" + "玛", "樱" + "羽", "can" + "on_ema"]
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".svg", ".ico", ".tif", ".tiff"}


class SkillPackTests(unittest.TestCase):
    def test_skills_count_and_skill_md(self):
        self.assertEqual(len(EXPECTED_SKILLS), 31)
        self.assertEqual(len(set(EXPECTED_SKILLS)), 31)
        skill_root = ROOT / "skills"
        dirs = sorted(p.name for p in skill_root.iterdir() if p.is_dir())
        self.assertEqual(len(dirs), 31)
        self.assertEqual(dirs, sorted(EXPECTED_SKILLS))
        for name in EXPECTED_SKILLS:
            sdir = skill_root / name
            skill_md = sdir / "SKILL.md"
            self.assertTrue(skill_md.is_file(), name)
            text = skill_md.read_text(encoding="utf-8")
            self.assertGreater(len(text.strip()), 500, name)
            self.assertTrue(text.startswith("---\n"), name)
            frontmatter = text.split("---\n", 2)[1]
            self.assertIn(f"name: {name}", frontmatter.splitlines(), name)
            files = [p for p in sdir.rglob("*") if p.is_file()]
            self.assertGreater(len(files), 1, name)
            for fp in files:
                self.assertIn(fp.suffix.lower(), {".md", ".json"}, str(fp))
                self.assertNotIn(fp.suffix.lower(), IMAGE_EXTS)
                if fp.suffix.lower() == ".json":
                    json.loads(fp.read_text(encoding="utf-8"))

    def test_index_csv_matches_disk(self):
        with open(INDEX_FILE, encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            self.assertEqual(
                reader.fieldnames,
                ["skill", "topic", "category", "file_count", "total_bytes", "description"],
            )
            rows = list(reader)
        self.assertEqual(len(rows), 31)
        self.assertEqual([r["skill"] for r in rows], sorted(EXPECTED_SKILLS))
        self.assertEqual({r["skill"] for r in rows}, set(EXPECTED_SKILLS))
        for row in rows:
            sdir = ROOT / "skills" / row["skill"]
            files = [p for p in sdir.rglob("*") if p.is_file()]
            self.assertEqual(int(row["file_count"]), len(files), row["skill"])
            self.assertEqual(int(row["total_bytes"]), sum(p.stat().st_size for p in files), row["skill"])
            self.assertTrue(row["topic"])
            self.assertTrue(row["category"])


class StylesDataTests(unittest.TestCase):
    def test_styles_json_structure_and_clean_prompts(self):
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        self.assertNotIn("character", data)
        self.assertEqual(data["count"], 38)
        self.assertEqual(len(data["styles"]), 38)
        ids = [s["id"] for s in data["styles"]]
        self.assertEqual(len(set(ids)), 38)
        self.assertIn("E01", ids)
        for s in data["styles"]:
            self.assertIs(type(s["verified"]), bool)
            self.assertTrue(s["prompt"].strip())
            self.assertTrue(s["family"].strip())
            self.assertNotIn("source", s)
            for token in CHAR_NAME_TOKENS:
                self.assertNotIn(token, s["prompt"], s["id"])
            for internal_name in ["艾" + "玛", "樱" + "羽", "望" + "舒", "雪" + "团"]:
                self.assertNotIn(internal_name, s["name"], s["id"])
                self.assertNotIn(internal_name, s["family"], s["id"])
                self.assertNotIn(internal_name, s["note"], s["id"])


class CliSmokeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cwd = Path(self.tmp.name)
        self.env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
        self.data = json.loads(DATA_FILE.read_text(encoding="utf-8"))

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args: str) -> subprocess.CompletedProcess:
        proc = subprocess.run(
            [sys.executable, "-B", str(CLI), *args],
            cwd=str(self.cwd),
            env=self.env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
        )
        self.assertEqual(proc.returncode, 0, f"args={args}\nstdout={proc.stdout}\nstderr={proc.stderr}")
        return proc

    def test_list_json_and_filters(self):
        rows = json.loads(self.run_cli("list", "--json").stdout)
        self.assertIsInstance(rows, list)
        self.assertEqual(len(rows), 38)

        verified_rows = json.loads(self.run_cli("list", "--verified", "--json").stdout)
        self.assertGreater(len(verified_rows), 0)
        self.assertLess(len(verified_rows), 38)
        self.assertTrue(all(r["verified"] is True for r in verified_rows))

        plain = self.run_cli("list").stdout
        self.assertIn("E01", plain)
        self.assertIn("verified=", plain)

        grep_rows = json.loads(self.run_cli("list", "--grep", "水墨", "--json").stdout)
        self.assertGreater(len(grep_rows), 0)
        self.assertLess(len(grep_rows), 38)
        for r in grep_rows:
            hay = " ".join(str(r.get(k, "")) for k in ("id", "name", "family", "type", "prompt"))
            self.assertIn("水墨", hay)

    def test_spec_json_and_no_implicit_cache(self):
        files_before = {p.relative_to(ROOT) for p in ROOT.rglob("*") if p.is_file()}
        out = self.run_cli("spec", "E01", "--json").stdout
        spec = json.loads(out)
        self.assertEqual(spec["id"], "E01")
        self.assertIn("variants", spec)
        self.assertGreater(len(spec["variants"]), 0)
        spec2 = json.loads(self.run_cli("spec", "E01", "--variants", "2", "--json").stdout)
        self.assertEqual(len(spec2["variants"]), 2)
        files_after = {p.relative_to(ROOT) for p in ROOT.rglob("*") if p.is_file()}
        self.assertEqual(files_before, files_after)

    def test_prompt_compose_with_and_without_character(self):
        entry = next(s for s in self.data["styles"] if s["id"] == "E03")
        with_char = self.run_cli("prompt", "E03", "--character", "a girl").stdout
        self.assertIn("a girl", with_char)
        self.assertIn(entry["prompt"].splitlines()[0][:12], with_char)

        without_char = self.run_cli("prompt", "E03").stdout
        self.assertIn(entry["prompt"][:20], without_char)
        self.assertEqual(without_char.strip(), entry["prompt"].strip())
        self.assertNotIn("a girl", without_char)
        for token in CHAR_NAME_TOKENS:
            self.assertNotIn(token, without_char)

    def test_out_and_custom_data_paths(self):
        spec_path = self.cwd / "out_dir" / "spec.json"
        self.run_cli("spec", "E01", "--out", str(spec_path))
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
        self.assertEqual(spec["id"], "E01")

        prompt_path = self.cwd / "out_dir" / "prompt.txt"
        self.run_cli("prompt", "E02", "--character", "a girl", "--out", str(prompt_path))
        ptext = prompt_path.read_text(encoding="utf-8")
        self.assertIn("a girl", ptext)
        self.assertNotIn("\r", ptext)

        custom = {"version": 1, "count": 1, "styles": [self.data["styles"][0]]}
        custom_path = self.cwd / "custom_styles.json"
        custom_path.write_text(json.dumps(custom, ensure_ascii=False), encoding="utf-8")
        r1 = json.loads(self.run_cli("list", "--data", str(custom_path), "--json").stdout)
        r2 = json.loads(self.run_cli("--data", str(custom_path), "list", "--json").stdout)
        self.assertEqual(len(r1), 1)
        self.assertEqual(r1, r2)


class RepositoryHygieneTests(unittest.TestCase):
    def test_no_forbidden_strings(self):
        for fp in ROOT.rglob("*"):
            if not fp.is_file():
                continue
            text = fp.read_bytes().decode("utf-8")
            low = text.lower()
            for token in FORBIDDEN_TOKENS:
                self.assertNotIn(token.lower(), low, f"forbidden token found in {fp.relative_to(ROOT)}")

    def test_no_images_pycache_extra_py_or_bad_line_endings(self):
        py_files = sorted(
            p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*.py") if p.is_file()
        )
        self.assertEqual(
            py_files,
            ["style_mixer.py", "tests/test_recipes.py", "tools/pixel_postprocess.py"],
        )
        for fp in ROOT.rglob("*"):
            if not fp.is_file():
                continue
            self.assertNotEqual(fp.suffix.lower(), ".pyc")
            self.assertNotIn("__pycache__", fp.parts)
            self.assertNotIn(fp.suffix.lower(), IMAGE_EXTS)
            raw = fp.read_bytes()
            self.assertNotIn(b"\r", raw, f"CR found in {fp.relative_to(ROOT)}")
            self.assertFalse(raw.startswith(b"\xef\xbb\xbf"), f"BOM found in {fp.relative_to(ROOT)}")
            raw.decode("utf-8")


class AddOnAndToolTests(unittest.TestCase):
    def test_pixel_postprocess_tool_syntax_and_readme_ref(self):
        path = ROOT / "tools" / "pixel_postprocess.py"
        self.assertTrue(path.is_file())
        source = path.read_text(encoding="utf-8")
        compile(source, str(path), "exec")
        r_en = (ROOT / "README.md").read_text(encoding="utf-8")
        r_zh = (ROOT / "README.zh.md").read_text(encoding="utf-8")
        self.assertTrue("tools/pixel_postprocess.py" in r_en or "tools/pixel_postprocess.py" in r_zh)

    def test_qwen_addendum_header_in_eight_prompt_libraries(self):
        skills = [
            "rubber-hose-animation-illustration",
            "surrealist-illustration",
            "postmodern-illustration",
            "van-gogh-impressionist-illustration",
            "genshin-illustration",
            "soviet-constructivist-illustration",
            "chibi-cute-character-illustration",
            "ukiyo-e-japanese-painting-illustration",
        ]
        marker = "千问 qwen-image-3.0 实测优化增补版"
        for name in skills:
            text = (ROOT / "skills" / name / "references" / "prompt-library.md").read_text(encoding="utf-8")
            self.assertIn(marker, text, name)


if __name__ == "__main__":
    unittest.main()
