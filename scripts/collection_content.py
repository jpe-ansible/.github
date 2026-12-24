"""Compare collection content before and after a change.

Five kinds of finding are counted for every collection below a directory. A kind
fails only when its count rises, so existing findings stay tolerated and new ones
are not. A matched private value is never printed, only its path and line.
"""

from __future__ import annotations

import argparse
import ipaddress
import os
import re
import sys
from collections import Counter
from pathlib import Path

KINDS = ("private_values", "env_lookups", "undeclared_collections",
         "roles_without_argument_specs", "roles_without_readme")
PATH_KINDS = frozenset(KINDS[:2])
CONTENT_DIRS = ("roles", "playbooks", "plugins")
SKIP_DIRS = frozenset({"tests", "molecule", ".git", ".ansible", ".cache",
                       ".venv", "node_modules"})
DOCUMENTED = frozenset({"README.md", "CHANGELOG.md"})
# The three private blocks as numbers, so that a disclosure scan finds no private address here.
RFC1918 = tuple(ipaddress.ip_network((high << 16, bits))
                for high, bits in ((0x0A00, 8), (0xAC10, 12), (0xC0A8, 16)))
NETWORKS = frozenset(str(network) for network in RFC1918)

ADDRESS = re.compile(r"(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?!\d|\.\d)")
CHANNEL = re.compile(r"(?<![0-9A-Za-z])[CDGU][0-9][0-9A-Z]{7,9}(?![0-9A-Za-z])")
ENV_LOOKUP = re.compile(
    r"""(?<![\w])(?:lookup|query|q)\s*\(\s*\\?['"]{1,2}(?:ansible\.builtin\.)?env\\?['"]""")
NAMESPACE = re.compile(r"""^namespace:\s*['"]?([\w.-]+)""", re.M)
PACKAGE = re.compile(r"""^name:\s*['"]?([\w.-]+)""", re.M)
DEPENDENCIES = re.compile(r"^dependencies:", re.M)
DEPENDENCY = re.compile(r"""\b(\w+\.\w+)['"]?\s*:""")
PREFIX = re.compile(r"/(\d{1,3})")
NEXT_KEY = re.compile(r"^(?=[^\s#])", re.M)


def _read(path: Path) -> str | None:
    if path.is_symlink() or path.name in DOCUMENTED:
        return None
    try:
        return path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return None


def _line(text: str, offset: int) -> str:
    """The line number of an offset, as the tail of a path:line finding."""
    return str(text.count("\n", 0, offset) + 1)


def _collections(root: Path) -> list[Path]:
    found: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(name for name in dirnames if name not in SKIP_DIRS)
        if "galaxy.yml" in filenames:
            found.append(Path(dirpath))
            dirnames[:] = []
    return found


def _content_files(collection: Path) -> list[tuple[Path, str]]:
    files: list[tuple[Path, str]] = []
    for section in CONTENT_DIRS:
        for dirpath, dirnames, filenames in os.walk(collection / section):
            dirnames.sort()
            files.extend((Path(dirpath) / name, section) for name in sorted(filenames))
    return files


def _filled(directory: Path) -> bool:
    for dirpath, dirnames, filenames in os.walk(directory):
        dirnames[:] = [name for name in dirnames if name not in SKIP_DIRS]
        if any(not (Path(dirpath) / name).is_symlink() for name in filenames):
            return True
    return False


def _roles(collection: Path) -> list[Path]:
    roles = collection / "roles"
    if not roles.is_dir():
        return []
    return [role for role in sorted(roles.iterdir())
            if role.is_dir() and role.name not in SKIP_DIRS and _filled(role)]


def _argument_spec(role: Path) -> bool:
    meta = role / "meta"
    if any((meta / name).is_file() for name in ("argument_specs.yml", "argument_specs.yaml")):
        return True
    texts = [_read(meta / name) or "" for name in ("main.yml", "main.yaml")]
    return any(line.startswith("argument_specs:")
               for text in texts for line in text.splitlines())


def _galaxy(path: Path) -> tuple[str, frozenset[str]]:
    text = _read(path) or ""
    declared = DEPENDENCIES.search(text)
    block = NEXT_KEY.split(text[declared.end():], maxsplit=1)[0] if declared else ""
    namespace, package = NAMESPACE.search(text), PACKAGE.search(text)
    own = f"{namespace.group(1)}.{package.group(1)}" if namespace and package else ""
    return own, frozenset(DEPENDENCY.findall(block))


def _private(text: str) -> list[int]:
    offsets: list[int] = []
    for match in ADDRESS.finditer(text):
        candidate = match.group()
        prefix = PREFIX.match(text[match.end():])
        if prefix and f"{candidate}/{prefix.group(1)}" in NETWORKS:
            # A complete RFC 1918 block written as a network is generic, not private.
            continue
        try:
            address = ipaddress.ip_address(candidate)
        except ValueError:
            continue
        if any(address in network for network in RFC1918):
            offsets.append(match.start())
    for match in CHANNEL.finditer(text):
        word = match.group()
        if any(char.isdigit() for char in word) and sum(char.isalpha() for char in word) >= 2:
            offsets.append(match.start())
    return offsets


def find(root: Path, namespaces: list[str]) -> dict[str, list[str]]:
    joined = "|".join(re.escape(name) for name in namespaces)
    # A name counts on its own or after "ansible_collections." in an import. Web addresses and systemd units do not.
    pattern = (re.compile(rf"(?:(?<![A-Za-z0-9_./@-])|(?<=ansible_collections\.))({joined})"
                          r"\.(?!github\.io\b)([A-Za-z0-9_]+)\.(?!(?:service|timer|socket)\b)[A-Za-z0-9_]+")
               if joined else None)
    findings: dict[str, list[str]] = {kind: [] for kind in KINDS}
    for collection in _collections(root):
        galaxy = collection / "galaxy.yml"
        own, dependencies = _galaxy(galaxy)
        galaxy_path = galaxy.relative_to(root).as_posix()
        used: set[str] = set()
        for path, section in _content_files(collection):
            text = _read(path)
            if text is None:
                continue
            relative = path.relative_to(root).as_posix()
            for offset in _private(text):
                findings["private_values"].append(f"{relative}:{_line(text, offset)}")
            if section == "roles":
                for match in ENV_LOOKUP.finditer(text):
                    findings["env_lookups"].append(
                        f"{relative}:{_line(text, match.start())}")
            if pattern:
                used |= {f"{m.group(1)}.{m.group(2)}" for m in pattern.finditer(text)}
        for name in sorted(used):
            if name not in dependencies and name != own:
                findings["undeclared_collections"].append(f"{galaxy_path}: {name}")
        for role in _roles(collection):
            relative = role.relative_to(root).as_posix()
            if not _argument_spec(role):
                findings["roles_without_argument_specs"].append(relative)
            if not (role / "README.md").is_file():
                findings["roles_without_readme"].append(relative)
    for kind in KINDS:
        findings[kind] = sorted(findings[kind])
    return findings


def _new(before: list[str], after: list[str], by_path: bool) -> list[str]:
    """Findings of a kind that rose: the new ones, or every one in a file that grew."""
    if not by_path:
        return [finding for finding in after if finding not in set(before)]
    counts = [Counter(finding.rsplit(":", 1)[0] for finding in findings)
              for findings in (before, after)]
    risen = {path for path, count in counts[1].items() if count > counts[0].get(path, 0)}
    return [finding for finding in after if finding.rsplit(":", 1)[0] in risen]


def _table(before: dict[str, list[str]], after: dict[str, list[str]]) -> str:
    rows = ["| Kind | Before | After |", "| --- | --- | --- |"]
    return "\n".join(rows + [f"| {kind} | {len(before[kind])} | {len(after[kind])} |"
                             for kind in KINDS])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path, help="directory to compare from")
    parser.add_argument("after", type=Path, help="directory to compare to")
    parser.add_argument("--namespace", action="append", default=[], dest="namespaces",
                        help="namespace of own collections")
    args = parser.parse_args(argv)
    for directory in (args.before, args.after):
        if not directory.is_dir():
            parser.error(f"{directory} is not a directory")
    before = find(args.before, args.namespaces)
    after = find(args.after, args.namespaces)
    if not _collections(args.after):
        print("no collection here")
        return 0
    report = _table(before, after)
    print(report)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write(report + "\n")
    failed = False
    for kind in KINDS:
        if len(after[kind]) <= len(before[kind]):
            continue
        failed = True
        print(f"::error::{kind}: {len(before[kind])} before, {len(after[kind])} after")
        for finding in _new(before[kind], after[kind], kind in PATH_KINDS):
            print(finding)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))