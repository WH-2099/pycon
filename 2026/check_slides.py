import ast
import hashlib
import json
import struct
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from slide_content import DETAILS, SLIDES, content_slide

ROOT = Path(__file__).parent
EXPECTED = {
    "02-01-pause": "READY\nHELLO\nclosed",
    "02-02-wait": "waiting\nother work\nresumed",
    "02-03-ownership": "response\nlog written",
    "02-04-taskgroup": "cleaned\n1",
    "02-05-structure": "('profile', 'body', 'comments')",
    "03-01-processes": "[332833500, 2664667000]",
    "03-02-interpreters": "[332833500, 2664667000]",
    "03-03-threads": "[332833500, 2664667000]",
    "04-01-boundaries": "('count', 1)",
    "04-08-lock": "one cached object",
}


def check() -> None:
    prompts = json.loads((ROOT / "slide_assets/prompts.json").read_text())
    notebook = ast.parse((ROOT / "slides.py").read_text())
    embedded = [
        node.args[0].value
        for node in ast.walk(notebook)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "content_slide"
        and isinstance(node.args[0], ast.Constant)
    ]
    assert embedded == list(SLIDES), "Missing, duplicated, or reordered slides"
    cells = [
        node.name
        for node in notebook.body
        if isinstance(node, ast.FunctionDef) and node.name != "_"
    ]
    assert len(cells) == 30, cells
    assert cells[:3] == ["cover_warmup", "cover_title", "chapter_one_eva"]
    assert cells[-4:] == [
        "chapter_05_summary",
        "chapter_05_outlook",
        "chapter_05_02_bocpy",
        "collaboration_thanks",
    ]
    for chapter, first in (
        (2, "02_01_pause"),
        (3, "03_04_parallel"),
        (4, "04_01_boundaries"),
    ):
        position = cells.index(f"chapter_transition_{chapter}")
        assert cells[position + 1] == f"chapter_{first}"
    assert {key for slide in SLIDES.values() for key in slide["details"]} == set(
        DETAILS
    ), "Every supporting topic must remain reachable in speaker notes"
    image_ids = {
        key
        for key, slide in SLIDES.items()
        if slide.get("image", True) and "example" not in slide
    }
    assert len(image_ids) == 19
    assert len(prompts) == len(image_ids)
    assert {item["id"] for item in prompts} == image_ids
    assert {
        path.stem for path in (ROOT / "public/illustrations").glob("*.png")
    } == image_ids
    for slide_id, slide in SLIDES.items():
        rendered = content_slide(slide_id).text
        visible, notes = rendered.split('<aside class="notes">', 1)
        assert visible.count("<img ") == int(slide_id in image_ids), slide_id
        assert visible.count("<pre") == int("example" in slide), slide_id
        assert "fragment" not in visible, slide_id
        if "example" in slide:
            assert slide["example"] in slide["details"], slide_id
        assert "mermaid" not in visible and 'type="radio"' not in visible, slide_id
        assert "来源" in notes and slide["details"], slide_id
    for item in prompts:
        path = ROOT / f"public/illustrations/{item['id']}.png"
        data = path.read_bytes()
        assert item["asset"] == path.relative_to(ROOT).as_posix()
        assert item["prompt"]
        assert item["tool"]
        assert item["generated_on"]
        assert data[:8] == b"\x89PNG\r\n\x1a\n", item["id"]
        assert list(struct.unpack(">II", data[16:24])) == item["dimensions"], item["id"]
        assert hashlib.sha256(data).hexdigest() == item["sha256"], item["id"]
        assert item["source"]


def check_examples() -> None:
    with TemporaryDirectory(prefix="pycon-slide-examples-") as temporary:
        for slide_id, slide in DETAILS.items():
            assert slide["sources"] and slide["notes"], slide_id
            if not slide.get("run"):
                continue
            script = Path(temporary, slide_id.replace("-", "_") + ".py")
            script.write_text(slide["code"], encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(script)],
                check=False,
                capture_output=True,
                text=True,
                timeout=15,
            )
            if slide.get("requires") == "free-threaded" and sys._is_gil_enabled():
                assert result.returncode == 1 and "GIL" in result.stderr, slide_id
                continue
            assert result.returncode == 0, (slide_id, result.stderr)
            if slide_id == "04-02-race":
                assert result.stdout.startswith("['built', 'built']"), result.stdout
            else:
                assert result.stdout.strip() == EXPECTED[slide_id], slide_id


if __name__ == "__main__":
    check()
    check_examples()
