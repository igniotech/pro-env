"""Copy everything under the local ``templates`` directory into a project.

The canonical templates live beside this script. The destination project is
selected interactively when the script runs.
"""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path


SCRIPT_ROOT = Path(__file__).resolve().parent
TEMPLATE_ROOT = SCRIPT_ROOT / "templates"


def discover_template_paths() -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Discover all template files and directories, including empty ones."""
    files: list[str] = []
    directories: list[str] = []

    for path in TEMPLATE_ROOT.rglob("*"):
        relative_path = path.relative_to(TEMPLATE_ROOT).as_posix()
        if path.is_dir():
            directories.append(relative_path)
        elif path.is_file():
            files.append(relative_path)

    return tuple(sorted(files)), tuple(
        sorted(directories, key=lambda item: (item.count("/"), item))
    )


def wait_before_close() -> None:
    """Keep a double-clicked Windows console open long enough to read results."""
    if os.name == "nt" and sys.stdin.isatty():
        try:
            input("\nPress Enter to close this window...")
        except EOFError:
            pass


def prompt_for_target() -> Path | None:
    """Ask for an existing project directory and return its resolved path."""
    try:
        raw_path = input("Enter the absolute path of the target project directory: ").strip()
    except EOFError:
        print("No target path was provided.")
        return None

    if len(raw_path) >= 2 and raw_path[0] == raw_path[-1] and raw_path[0] in "\"'":
        raw_path = raw_path[1:-1].strip()

    if not raw_path:
        print("No target path was provided.")
        return None

    target_root = Path(raw_path).expanduser()
    if not target_root.is_absolute():
        print("The target path must be absolute.")
        return None

    target_root = target_root.resolve()
    if not target_root.is_dir():
        print(f"The target directory does not exist or is not a directory:\n{target_root}")
        return None

    return target_root


def find_template_mismatches(target_root: Path) -> list[str]:
    """Return differing target files contained in matching template subdirs."""
    _, template_directories = discover_template_paths()
    matching_directories = {
        relative_path
        for relative_path in template_directories
        if (target_root / relative_path).is_dir()
    }

    mismatches: list[str] = []
    for destination in target_root.rglob("*"):
        if destination.is_dir():
            continue
        if not destination.is_file() and not destination.is_symlink():
            continue

        relative_path = destination.relative_to(target_root).as_posix()
        parent_path = destination.parent.relative_to(target_root).as_posix()

        # Root-level template files are project-wide starter documents; compare
        # only files inside matching template/target subdirectories.
        if parent_path not in matching_directories:
            continue

        template = TEMPLATE_ROOT / relative_path
        if not template.is_file():
            mismatches.append(relative_path)
            continue

        try:
            if destination.read_bytes() != template.read_bytes():
                mismatches.append(relative_path)
        except OSError:
            # An unreadable target file cannot be verified against its template.
            mismatches.append(relative_path)

    return sorted(mismatches)


def print_section_heading(title: str) -> None:
    """Print a section title framed by a plain-text divider."""
    divider = "=" * 60
    print(f"\n{divider}\n {title}\n{divider}")


def main() -> int:
    if not TEMPLATE_ROOT.is_dir():
        print(f"Project Environment Initializer cancelled: templates directory not found:\n{TEMPLATE_ROOT}")
        print("No destination paths were created or changed.")
        return 1

    template_files, template_directories = discover_template_paths()
    target_root = prompt_for_target()
    if target_root is None:
        return 1

    # Avoid copying files back into the initializer's canonical project.
    if target_root == SCRIPT_ROOT:
        print(f"No changes made: the target cannot be the Project Environment Initializer directory:\n{SCRIPT_ROOT}")
        return 1

    copied: list[str] = []
    created_directories: list[str] = []
    conflicts: list[str] = []
    failures: list[tuple[str, str]] = []

    for relative_path in template_directories:
        destination = target_root / relative_path

        if destination.exists() or destination.is_symlink():
            if destination.is_dir() and not destination.is_symlink():
                continue
            conflicts.append(relative_path)
            print(f"CONFLICT (left unchanged)  {relative_path}")
            continue

        try:
            destination.mkdir(parents=True, exist_ok=True)
            created_directories.append(relative_path)
            print(f"CREATED DIRECTORY          {relative_path}")
        except OSError as error:
            failures.append((relative_path, str(error)))
            print(f"FAILED                     {relative_path}: {error}")

    for relative_path in template_files:
        source = TEMPLATE_ROOT / relative_path
        destination = target_root / relative_path

        # A dangling symlink is also an existing target and must not be replaced.
        if destination.exists() or destination.is_symlink():
            conflicts.append(relative_path)
            print(f"CONFLICT (left unchanged)  {relative_path}")
            continue

        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            # Exclusive creation prevents overwriting a file that appears after
            # the existence check (for example, due to a concurrent run).
            with source.open("rb") as source_file, destination.open("xb") as destination_file:
                shutil.copyfileobj(source_file, destination_file)
            copied.append(relative_path)
            print(f"CREATED                    {relative_path}")
        except FileExistsError:
            conflicts.append(relative_path)
            print(f"CONFLICT (left unchanged)  {relative_path}")
        except OSError as error:
            failures.append((relative_path, str(error)))
            print(f"FAILED                     {relative_path}: {error}")

    print_section_heading("Project Environment Initializer summary")
    print(f"  Target:             {target_root}")
    print(f"  Files created:      {len(copied)}")
    print(f"  Directories created: {len(created_directories)}")
    print(f"  Conflicts:          {len(conflicts)} (existing paths were not changed)")
    print(f"  Failures:           {len(failures)}")

    mismatches = find_template_mismatches(target_root)
    print_section_heading("Template mismatches (by matching subdirectories)")
    if mismatches:
        for relative_path in mismatches:
            print(f"  {relative_path}")
    else:
        print("  None found.")

    if failures:
        return 1
    return 0


if __name__ == "__main__":
    exit_code = main()
    wait_before_close()
    raise SystemExit(exit_code)
