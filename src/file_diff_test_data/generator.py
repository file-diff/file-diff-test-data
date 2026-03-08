from __future__ import annotations

import argparse
import json
import random
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw


DIR_WORDS = [
    "project_aurora",
    "recetas_familia",
    "données_clients",
    "überblick_team",
    "анализ_рынка",
    "旅行メモ",
    "arquivos_antigos",
    "muzyka_live",
    "svenska_foton",
    "وثائق_مهمة",
]

FILE_STEMS = [
    "meeting_notes",
    "lista_de_tareas",
    "rapport_annuel",
    "überblick_status",
    "код_пример",
    "旅程プラン",
    "inventário",
    "próximos_passos",
    "resumen_cliente",
    "projekt_szkic",
]

HTML_TITLES = [
    "Team Dashboard",
    "Informe de Proyecto",
    "Résumé du Sprint",
    "写真ギャラリー",
    "Отчёт по релизу",
]

PNG_PALETTES = [
    ((38, 70, 83), (66, 179, 245), (241, 250, 238)),
    ((76, 29, 149), (236, 72, 153), (249, 168, 212)),
    ((22, 101, 52), (74, 222, 128), (220, 252, 231)),
]


@dataclass(frozen=True)
class GenerationConfig:
    output_dir: Path
    depth: int = 3
    max_subdirs: int = 3
    files_per_directory: int = 7
    seed: int | None = None


def _safe_depth(value: int) -> int:
    return max(1, value)


def _build_directory_name(rng: random.Random, level: int, index: int) -> str:
    base = DIR_WORDS[(level + index + rng.randint(0, len(DIR_WORDS) - 1)) % len(DIR_WORDS)]
    return f"{base}_{level + 1}_{index + 1}"


def _build_file_stem(rng: random.Random, level: int, index: int) -> str:
    base = FILE_STEMS[(level * 3 + index + rng.randint(0, len(FILE_STEMS) - 1)) % len(FILE_STEMS)]
    return f"{base}_{level + 1}_{index + 1}"


def _write_text(path: Path, lines: list[str]) -> None:
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _write_cpp(path: Path, stem: str, level: int) -> None:
    class_name = "".join(part.capitalize() for part in stem.split("_") if part.isascii()) or "SampleReport"
    _write_text(
        path,
        [
            "#include <iostream>",
            "#include <string>",
            "",
            f"class {class_name} {{",
            "public:",
            f"    std::string summary() const {{ return \"Layer {level + 1} sample generated for diff testing\"; }}",
            "};",
            "",
            "int main() {",
            f"    {class_name} report;",
            "    std::cout << report.summary() << std::endl;",
            "    return 0;",
            "}",
        ],
    )


def _write_js(path: Path, stem: str, level: int) -> None:
    _write_text(
        path,
        [
            "const tasks = [",
            '  { label: "render preview", done: true },',
            '  { label: "compare versions", done: false },',
            '  { label: "share summary", done: true },',
            "];",
            "",
            "export function summarizeTasks() {",
            "  return `Layer "
            + str(level + 1)
            + ": ${tasks.filter(task => task.done).length}/${tasks.length} complete`;",
            "}",
            "",
            f'console.log("{stem}", summarizeTasks());',
        ],
    )


def _write_html(path: Path, stem: str, rng: random.Random) -> None:
    title = HTML_TITLES[rng.randrange(len(HTML_TITLES))]
    _write_text(
        path,
        [
            "<!DOCTYPE html>",
            '<html lang="en">',
            "<head>",
            '  <meta charset="utf-8">',
            f"  <title>{title}</title>",
            "  <style>body{font-family:Arial,sans-serif;max-width:52rem;margin:2rem auto;}section{margin-bottom:1.5rem}</style>",
            "</head>",
            "<body>",
            f"  <h1>{title}</h1>",
            f"  <p>Sample page for <strong>{stem}</strong> generated for comparison testing.</p>",
            "  <section><h2>Highlights</h2><ul><li>Unicode filenames</li><li>Nested folders</li><li>Believable content</li></ul></section>",
            "  <section><h2>Next steps</h2><p>Review assets, compare snapshots, and archive the report.</p></section>",
            "</body>",
            "</html>",
        ],
    )


def _write_txt(path: Path, stem: str, level: int) -> None:
    _write_text(
        path,
        [
            f"{stem.replace('_', ' ').title()}",
            "",
            f"Folder depth: {level + 1}",
            "Owner: Sample Data Team",
            "Status: Ready for review",
            "",
            "- Capture believable fixtures",
            "- Include mixed languages in file names",
            "- Keep content realistic enough for diff tools",
        ],
    )


def _write_json(path: Path, stem: str, level: int) -> None:
    path.write_text(
        json.dumps(
            {
                "name": stem,
                "layer": level + 1,
                "tags": ["sample", "diff", "fixture"],
                "reviewers": ["Marta", "Noah", "Yuki"],
                "ready": True,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def _write_markdown(path: Path, stem: str) -> None:
    _write_text(
        path,
        [
            f"# {stem.replace('_', ' ').title()}",
            "",
            "## Checklist",
            "",
            "- [x] Draft folder structure",
            "- [x] Add believable fixture files",
            "- [ ] Compare against another tree",
        ],
    )


def _write_png(path: Path, rng: random.Random) -> None:
    width = rng.randint(48, 96)
    height = rng.randint(48, 96)
    background, accent, detail = PNG_PALETTES[rng.randrange(len(PNG_PALETTES))]
    image = Image.new("RGB", (width, height), background)
    draw = ImageDraw.Draw(image)

    for step in range(0, max(width, height), 8):
        draw.line((0, step, width, max(0, step - width // 3)), fill=accent, width=2)

    for _ in range(5):
        x0 = rng.randint(0, max(0, width - 12))
        y0 = rng.randint(0, max(0, height - 12))
        x1 = min(width - 1, x0 + rng.randint(8, 24))
        y1 = min(height - 1, y0 + rng.randint(8, 24))
        draw.rectangle((x0, y0, x1, y1), outline=detail, width=2)

    image.save(path, format="PNG")


def _write_file(path: Path, suffix: str, stem: str, level: int, rng: random.Random) -> None:
    if suffix == ".cpp":
        _write_cpp(path, stem, level)
    elif suffix == ".js":
        _write_js(path, stem, level)
    elif suffix == ".html":
        _write_html(path, stem, rng)
    elif suffix == ".txt":
        _write_txt(path, stem, level)
    elif suffix == ".json":
        _write_json(path, stem, level)
    elif suffix == ".md":
        _write_markdown(path, stem)
    elif suffix == ".png":
        _write_png(path, rng)


def _populate_directory(directory: Path, level: int, config: GenerationConfig, rng: random.Random) -> None:
    extensions = [".cpp", ".js", ".html", ".txt", ".json", ".md", ".png"]
    for index in range(max(1, config.files_per_directory)):
        stem = _build_file_stem(rng, level, index)
        suffix = extensions[index % len(extensions)]
        _write_file(directory / f"{stem}{suffix}", suffix, stem, level, rng)


def _create_tree(directory: Path, level: int, config: GenerationConfig, rng: random.Random) -> None:
    _populate_directory(directory, level, config, rng)
    if level + 1 >= _safe_depth(config.depth):
        return

    subdir_count = rng.randint(1, max(1, config.max_subdirs))
    for index in range(subdir_count):
        child = directory / _build_directory_name(rng, level, index)
        child.mkdir(parents=True, exist_ok=True)
        _create_tree(child, level + 1, config, rng)


def generate_tree(config: GenerationConfig) -> Path:
    rng = random.Random(config.seed)
    config.output_dir.mkdir(parents=True, exist_ok=True)
    _create_tree(config.output_dir, 0, config, rng)
    return config.output_dir


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate believable multilingual sample trees for diff testing.")
    parser.add_argument("output_dir", type=Path, help="Directory where the mock tree will be created.")
    parser.add_argument("--depth", type=int, default=3, help="Maximum directory depth to generate.")
    parser.add_argument("--max-subdirs", type=int, default=3, help="Maximum number of subdirectories per folder.")
    parser.add_argument(
        "--files-per-directory",
        type=int,
        default=7,
        help="Number of files to create in each directory.",
    )
    parser.add_argument("--seed", type=int, default=None, help="Optional random seed for reproducible output.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    config = GenerationConfig(
        output_dir=args.output_dir,
        depth=args.depth,
        max_subdirs=args.max_subdirs,
        files_per_directory=args.files_per_directory,
        seed=args.seed,
    )
    generate_tree(config)
    return 0
