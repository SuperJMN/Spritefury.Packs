#!/usr/bin/env python3
from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile


@dataclass(frozen=True)
class ArchiveSpec:
    name: str
    output_name: str
    roots: tuple[str, ...]
    required_entries: tuple[str, ...]


ARCHIVES = (
    ArchiveSpec(
        name="suppa-creatures",
        output_name="suppa-creatures.fury",
        roots=("suppa-creatures",),
        required_entries=(
            "arena.install.json",
            "suppa-creatures/pack.json",
            "suppa-creatures/arena.tower.json",
            "suppa-creatures/docs/ASSET_SOURCES.md",
            "suppa-creatures/assets/creatures/mochibun/front.png",
            "suppa-creatures/assets/creatures/ironhowl/front.png",
        ),
    ),
)

IGNORED_SEGMENTS = {".DS_Store", "__MACOSX"}


def main() -> int:
    parser = argparse.ArgumentParser(description="Build installable Spritefury pack archives.")
    parser.add_argument(
        "--source",
        default=Path.cwd(),
        type=Path,
        help="Repository root containing pack directories.",
    )
    parser.add_argument(
        "--output",
        default=Path("artifacts/release"),
        type=Path,
        help="Directory where .fury files are written.",
    )
    args = parser.parse_args()

    source_root = args.source.resolve()
    output_root = args.output.resolve()
    output_root.mkdir(parents=True, exist_ok=True)

    for spec in ARCHIVES:
        archive_path = output_root / spec.output_name
        create_archive(source_root, archive_path, spec)
        print(f"{spec.name}: {archive_path}")

    return 0


def create_archive(source_root: Path, archive_path: Path, spec: ArchiveSpec) -> None:
    for root_name in spec.roots:
        root_path = source_root / root_name
        if not root_path.is_dir():
            raise FileNotFoundError(f"Expected pack root '{root_path}' to exist.")

    temporary_path = archive_path.with_suffix(f"{archive_path.suffix}.tmp")
    if temporary_path.exists():
        temporary_path.unlink()

    entries: set[str] = set()
    try:
        with ZipFile(temporary_path, "w", compression=ZIP_DEFLATED) as archive:
            manifest_path = source_root / "arena.install.json"
            if not manifest_path.is_file():
                raise FileNotFoundError(f"Expected install manifest '{manifest_path}' to exist.")

            archive.write(manifest_path, "arena.install.json")
            entries.add("arena.install.json")

            for root_name in spec.roots:
                root_path = source_root / root_name
                for file_path in sorted(root_path.rglob("*"), key=lambda path: path.as_posix()):
                    if not file_path.is_file() or should_ignore(file_path):
                        continue

                    relative_path = file_path.relative_to(source_root)
                    entry_name = PurePosixPath(relative_path.as_posix()).as_posix()
                    archive.write(file_path, entry_name)
                    entries.add(entry_name)

        missing = [entry for entry in spec.required_entries if entry not in entries]
        if missing:
            raise FileNotFoundError(
                f"Archive '{spec.output_name}' is missing required entries: {', '.join(missing)}"
            )

        temporary_path.replace(archive_path)
    except Exception:
        if temporary_path.exists():
            temporary_path.unlink()
        raise


def should_ignore(path: Path) -> bool:
    return any(part in IGNORED_SEGMENTS for part in path.parts)


if __name__ == "__main__":
    raise SystemExit(main())
