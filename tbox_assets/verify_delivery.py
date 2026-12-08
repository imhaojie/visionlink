#!/usr/bin/env python3
from __future__ import annotations

import ast
import hashlib
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "tbox_assets" / "deliverable_manifest.md"

JSON_FILES = [
    ROOT / "tbox_assets" / "workflow_blueprint.json",
    ROOT / "tbox_assets" / "visionlink_intents.json",
    ROOT / "tbox_assets" / "visual_test_assets.json",
]

PNG_FILES = [
    ROOT / "tmp" / "visionlink_tbox_test_scene.png",
    ROOT / "tmp" / "visionlink_tbox_ocr_sign.png",
    ROOT / "tmp" / "visionlink_tbox_obstacle_scene.png",
    ROOT / "tmp" / "visionlink_tbox_pointer_scene.png",
    ROOT / "tbox_assets" / "visionlink_submission_poster.png",
]

HTML_REQUIRED_SNIPPETS = [
    "助盲向导 GPASS Local Simulator",
    "const cases = [",
    "T-101",
    "T-102",
    "T-105",
    "M-301",
    "classifyPrompt",
    "runSimulation",
    "../tmp/visionlink_tbox_test_scene.png",
    "../tmp/visionlink_tbox_ocr_sign.png",
    "../tmp/visionlink_tbox_obstacle_scene.png",
    "../tmp/visionlink_tbox_pointer_scene.png",
]

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def ok(message: str) -> None:
    print(f"OK   {message}")


def fail(message: str) -> None:
    print(f"FAIL {message}")
    raise SystemExit(1)


def assert_exists(path: Path) -> None:
    if not path.exists():
        fail(f"missing {path}")


def parse_manifest_hashes() -> list[tuple[str, str]]:
    text = MANIFEST.read_text(encoding="utf-8")
    match = re.search(r"```text\n(.*?)\n```", text, flags=re.S)
    if not match:
        fail("manifest hash block not found")
    rows: list[tuple[str, str]] = []
    for line in match.group(1).splitlines():
        if not line.strip():
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            fail(f"bad manifest hash line: {line}")
        rows.append((parts[0], parts[1]))
    return rows


def verify_manifest_hashes() -> None:
    rows = parse_manifest_hashes()
    for expected, rel in rows:
        path = ROOT / rel
        assert_exists(path)
        actual = sha256(path)
        if actual != expected:
            fail(f"hash mismatch {rel}: expected {expected}, got {actual}")
    ok(f"manifest hash block covers {len(rows)} files")


def verify_json_files() -> None:
    for path in JSON_FILES:
        assert_exists(path)
        json.loads(path.read_text(encoding="utf-8"))
    ok(f"json valid: {len(JSON_FILES)} files")


def verify_python_files() -> None:
    for path in [
        ROOT / "tbox_assets" / "generate_visual_test_assets.py",
        ROOT / "tbox_assets" / "generate_submission_poster.py",
        ROOT / "tbox_assets" / "verify_delivery.py",
        ROOT / "tbox_assets" / "verify_hardware_preview.py",
    ]:
        assert_exists(path)
        ast.parse(path.read_text(encoding="utf-8"))
    ok("python syntax valid")


def verify_png_files() -> None:
    png_sig = b"\x89PNG\r\n\x1a\n"
    for path in PNG_FILES:
        assert_exists(path)
        data = path.read_bytes()[:8]
        if data != png_sig:
            fail(f"not a PNG file: {path}")
    ok(f"png signatures valid: {len(PNG_FILES)} files")


def verify_html() -> None:
    path = ROOT / "tbox_assets" / "visionlink_local_demo.html"
    assert_exists(path)
    text = path.read_text(encoding="utf-8")
    for snippet in HTML_REQUIRED_SNIPPETS:
        if snippet not in text:
            fail(f"html missing snippet: {snippet}")
    ok("local simulator html contains required flows")


def main() -> int:
    assert_exists(MANIFEST)
    verify_json_files()
    verify_python_files()
    verify_png_files()
    verify_html()
    verify_manifest_hashes()
    ok("repository verification complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
