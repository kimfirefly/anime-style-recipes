#!/usr/bin/env python3
"""Offline text-only art-style recipe mixer.

Selects styles from data/styles.json and exports either a structured recipe spec
or a final text prompt combined with a user-supplied character description.
Uses Python standard library only and never invokes external image generators.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parent / "data" / "styles.json"

SHOTS = [
    ("full-body", "全身立绘构图，从头到脚完整入画，双脚不被画面下缘切掉，下缘留白。"),
    ("half-body", "半身构图，取景到腰部以上，人物占画面高度约七成。"),
    ("offset", "主体偏左放置，右侧留出大片空白，视线指向留白处。"),
]

NEGATIVE_PREFIXES = ("不要", "负向")


def load_catalog(data_arg: str | None) -> dict:
    path = Path(data_arg).expanduser() if data_arg else DEFAULT_DATA
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or not isinstance(data.get("styles"), list):
        raise ValueError(f"Invalid styles data format: {path}")
    return data


def find_style(catalog: dict, key: str) -> dict:
    needle = key.strip().lower()
    styles = catalog["styles"]
    for s in styles:
        if s["id"].lower() == needle:
            return s
    for s in styles:
        if s["name"].lower() == needle:
            return s
    hits = [s for s in styles if needle in s["name"].lower()]
    if len(hits) == 1:
        return hits[0]
    if len(hits) > 1:
        choices = ", ".join(f"{h['id']} {h['name']}" for h in hits)
        raise KeyError(f"Ambiguous style '{key}', match by ID. Candidates: {choices}")
    raise KeyError(f"Style not found: {key}")


def ratio_of(aspect: str) -> str:
    m = re.search(r"(\d{1,2})\s*[:x]\s*(\d{1,2})", aspect or "")
    return f"{m.group(1)}:{m.group(2)}" if m else "3:4"


def split_tail(prompt: str) -> tuple[str, str]:
    lines = prompt.strip().split("\n")
    for i in range(len(lines) - 1, -1, -1):
        stripped = lines[i].lstrip()
        if stripped.startswith(NEGATIVE_PREFIXES):
            body = "\n".join(lines[:i]).rstrip()
            tail = "\n".join(lines[i:]).strip()
            return body, tail
    return prompt.strip(), ""


def normalize_style_prompt(prompt: str) -> str:
    return prompt.replace("\r\n", "\n").strip("\n")


def build_spec(style: dict, variants_n: int = 3) -> dict:
    count = max(1, variants_n)
    prompts = []
    for i in range(count):
        shot_name, shot_text = SHOTS[i % len(SHOTS)]
        suffix = f"_{i // len(SHOTS) + 1}" if i >= len(SHOTS) else ""
        prompts.append(
            {
                "name": f"{style['id']}_{shot_name}{suffix}",
                "prompt": compose_variant(style["prompt"], "", shot_text),
                "aspect_ratio": ratio_of(style["aspect"]),
            }
        )
    return {
        "id": style["id"],
        "name": style["name"],
        "type": style["type"],
        "family": style["family"],
        "aspect": style["aspect"],
        "aspect_ratio": ratio_of(style["aspect"]),
        "verified": bool(style["verified"]),
        "note": style["note"],
        "prompt": normalize_style_prompt(style["prompt"]).strip(),
        "variants": prompts,
    }


def compose_variant(style_prompt: str, character: str, shot_text: str = "") -> str:
    body, tail = split_tail(normalize_style_prompt(style_prompt))
    parts = [body]
    if shot_text:
        parts.append(shot_text)
    if character:
        parts.append(character)
    out = "\n".join(parts)
    if tail:
        out += "\n" + tail
    return out.strip()


def write_out(path_str: str, text: str) -> None:
    out_path = Path(path_str).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text.rstrip("\n") + "\n")


def cmd_list(args: argparse.Namespace) -> int:
    catalog = load_catalog(getattr(args, "data", None))
    rows = []
    for s in catalog["styles"]:
        if args.verified and not s["verified"]:
            continue
        if args.grep:
            kw = args.grep.lower()
            hay = " ".join(str(s.get(k, "")) for k in ("id", "name", "family", "type", "prompt")).lower()
            if kw not in hay:
                continue
        rows.append(s)
    if args.json:
        sys.stdout.write(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
        return 0
    for s in rows:
        mark = "yes" if s["verified"] else "no"
        sys.stdout.write(f"{s['id']:<5}  verified={mark:<3}  {s['aspect']:<8}  {s['name']}  [{s['family']}]\n")
    total_verified = sum(1 for s in catalog["styles"] if s["verified"])
    sys.stdout.write(f"{len(rows)} shown ({total_verified} verified of {len(catalog['styles'])} total)\n")
    return 0


def cmd_spec(args: argparse.Namespace) -> int:
    catalog = load_catalog(getattr(args, "data", None))
    style = find_style(catalog, args.id)
    spec = build_spec(style, args.variants)
    text = json.dumps(spec, ensure_ascii=False, indent=2)
    if args.out:
        write_out(args.out, text)
        sys.stderr.write(f"Wrote spec to {args.out}\n")
    sys.stdout.write(text + "\n")
    return 0


def cmd_prompt(args: argparse.Namespace) -> int:
    catalog = load_catalog(getattr(args, "data", None))
    style = find_style(catalog, args.id)
    character = (args.character or "").strip()
    variants_n = max(1, args.variants)
    if variants_n == 1:
        result = compose_variant(style["prompt"], character) + "\n"
    else:
        blocks = []
        for i in range(variants_n):
            shot_name, shot_text = SHOTS[i % len(SHOTS)]
            blocks.append(f"# {style['id']} variant {i + 1} ({shot_name})\n" + compose_variant(style["prompt"], character, shot_text))
        result = "\n\n".join(blocks) + "\n"
    if args.out:
        write_out(args.out, result)
        sys.stderr.write(f"Wrote prompt to {args.out}\n")
    sys.stdout.write(result)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Offline text-only art style mixer (no external image generation)."
    )
    parser.add_argument("--data", default=None, help="Path to custom styles.json (default: data/styles.json next to script)")
    sub = parser.add_subparsers(dest="command", required=True)

    def add_data_opt(p: argparse.ArgumentParser) -> None:
        p.add_argument("--data", default=argparse.SUPPRESS, help="Path to custom styles.json")

    p_list = sub.add_parser("list", help="List styles")
    add_data_opt(p_list)
    p_list.add_argument("--verified", action="store_true", help="Only show verified=true styles")
    p_list.add_argument("--grep", default="", metavar="KEYWORD", help="Filter by keyword (id/name/family/type/prompt)")
    p_list.add_argument("--json", action="store_true", help="Output JSON array")
    p_list.set_defaults(func=cmd_list)

    p_spec = sub.add_parser("spec", help="Export structured style recipe JSON")
    add_data_opt(p_spec)
    p_spec.add_argument("id", help="Style ID (e.g. E01) or exact name")
    p_spec.add_argument("--variants", type=int, default=3, metavar="N", help="Number of shot variants (default: 3)")
    p_spec.add_argument("--json", action="store_true", help="Output JSON (default behavior; kept for clarity)")
    p_spec.add_argument("--out", default="", metavar="PATH", help="Also write recipe JSON to PATH")
    p_spec.set_defaults(func=cmd_spec)

    p_prompt = sub.add_parser("prompt", help="Compose final text prompt")
    add_data_opt(p_prompt)
    p_prompt.add_argument("id", help="Style ID (e.g. E01) or exact name")
    p_prompt.add_argument("--character", default="", metavar="TEXT", help="Optional character description to insert")
    p_prompt.add_argument("--variants", type=int, default=1, metavar="N", help="Number of shot variants (default: 1)")
    p_prompt.add_argument("--out", default="", metavar="PATH", help="Also write prompt text to PATH")
    p_prompt.set_defaults(func=cmd_prompt)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args) or 0)
    except (KeyError, ValueError, OSError) as exc:
        msg = exc.args[0] if isinstance(exc, KeyError) and exc.args else str(exc)
        sys.stderr.write(f"Error: {msg}\n")
        return 2


if __name__ == "__main__":
    sys.exit(main())
