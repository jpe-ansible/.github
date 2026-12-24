"""Tests for scripts/collection_content.py."""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "collection_content.py"
KINDS = ("private_values", "env_lookups", "undeclared_collections",
         "roles_without_argument_specs", "roles_without_readme")

# Private values are built here from parts, so no complete value stands in this file.
ADDRESS = ".".join(("192", "168", "42", "7"))
BLOCKS = " ".join(f"{a}.{b}.0.0/{bits}" for a, b, bits in ((10, 0, 8), (172, 16, 12), (192, 168, 16)))
CHANNEL = "C" + "0" * 4 + "ABCDE"
SPEC = "---\nargument_specs:\n  main:\n    options: {}\n"
BASE = {
    "roles/demo/meta/argument_specs.yml": SPEC,
    "roles/demo/README.md": "# Demo\n",
    "roles/demo/tasks/main.yml": "- name: demo\n  ansible.builtin.debug:\n    msg: demo\n",
}
CASES = {
    "private-rfc1918-address": ("private_values", ADDRESS,
                                {"roles/demo/tests/note.yml": f"# The host is {ADDRESS}.\n"}),
    "private-chat-identifier": ("private_values", CHANNEL,
                                {"roles/demo/defaults/main.yml": f"demo_channel: {CHANNEL}\n"}),
    "env-lookup": ("env_lookups", None,
                   {"roles/demo/tasks/extra.yml":
                       "- name: extra\n  ansible.builtin.debug:\n"
                       "    msg: \"{{ lookup('env', 'HOME') }}\"\n"}),
    "env-lookup-escaped-quotes": ("env_lookups", None,
                                  {"roles/demo/tasks/extra.yml": 'msg: "{{ lookup(\\"env\\", \\"HOME\\") }}"\n'}),
    "env-lookup-doubled-quotes": ("env_lookups", None,
                                  {"roles/demo/tasks/extra.yml": "msg: '{{ lookup(''env'', ''HOME'') }}'\n"}),
    "undeclared-collection-import": ("undeclared_collections", None,
                                     {"plugins/filter/demo.py":
                                         "from ansible_collections.dryvist.other.plugins import demo\n"}),
    "undeclared-collection": ("undeclared_collections", None,
                              {"roles/demo/tasks/extra.yml":
                                  "- name: extra\n  ansible.builtin.debug:\n"
                                  "    msg: see dryvist.other.module\n"}),
    "role-without-argument-spec": ("roles_without_argument_specs", None,
                                   {"roles/nospecs/README.md": "# No specs\n"}),
    "role-without-readme": ("roles_without_readme", None,
                            {"roles/noreadme/meta/argument_specs.yml": SPEC}),
}


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _collection(root: Path, files: dict[str, str], galaxy: str = "") -> None:
    _write(root / "coll" / "galaxy.yml", galaxy or "namespace: dryvist\nname: own\n")
    for name, text in files.items():
        _write(root / "coll" / name, text)


def _run(before: Path, after: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(SCRIPT), str(before), str(after),
                           "--namespace", "dryvist"],
                          capture_output=True, text=True, check=False)


def _counts(report: str) -> dict[str, tuple[int, int]]:
    counts: dict[str, tuple[int, int]] = {}
    for line in report.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) == 3 and cells[0] in KINDS:
            counts[cells[0]] = int(cells[1]), int(cells[2])
    return counts


@pytest.mark.parametrize(("kind", "hidden", "planted"), CASES.values(), ids=CASES)
def test_one_new_finding_fails(tmp_path: Path, kind: str, hidden: str | None,
                               planted: dict[str, str]) -> None:
    before, after = tmp_path / "before", tmp_path / "after"
    _collection(before, BASE)
    _collection(after, {**BASE, **planted})
    baseline = _counts(_run(before, before).stdout)
    result = _run(before, after)
    assert result.returncode == 1
    assert f"::error::{kind}:" in result.stdout
    counts = _counts(result.stdout)
    assert counts[kind][1] == counts[kind][0] + 1
    for other, (old, new) in counts.items():
        if other != kind:
            assert (old, new) == (baseline[other][0], baseline[other][0])
    if hidden:
        assert hidden not in result.stdout


def test_unchanged_findings_pass(tmp_path: Path) -> None:
    before, after = tmp_path / "before", tmp_path / "after"
    files = {**BASE, "roles/demo/defaults/main.yml": f"demo_address: {ADDRESS}\n"}
    _collection(before, files)
    _collection(after, files)
    result = _run(before, after)
    assert result.returncode == 0
    assert _counts(result.stdout)["private_values"] == (1, 1)


def test_fewer_findings_pass(tmp_path: Path) -> None:
    before, after = tmp_path / "before", tmp_path / "after"
    _collection(before, {**BASE, "roles/demo/defaults/one.yml": f"a: {ADDRESS}\n",
                         "roles/demo/defaults/two.yml": f"b: {CHANNEL}\n"})
    _collection(after, {**BASE, "roles/demo/defaults/one.yml": f"a: {ADDRESS}\n"})
    result = _run(before, after)
    assert result.returncode == 0
    assert _counts(result.stdout)["private_values"] == (2, 1)


def test_moved_finding_passes(tmp_path: Path) -> None:
    before, after = tmp_path / "before", tmp_path / "after"
    _collection(before, {**BASE, "roles/demo/defaults/one.yml": f"a: {ADDRESS}\n"})
    _collection(after, {**BASE, "roles/demo/defaults/two.yml": f"b: {ADDRESS}\n"})
    result = _run(before, after)
    assert result.returncode == 0
    assert _counts(result.stdout)["private_values"] == (1, 1)


def test_decoys_do_not_count(tmp_path: Path) -> None:
    before, after = tmp_path / "before", tmp_path / "after"
    before.mkdir()
    _collection(after, {
        "roles/ok/meta/main.yml": "galaxy_info: {}\n" + SPEC,
        "roles/ok/README.md": "# Ok\n",
        "roles/ok/tasks/main.yml": (
            "- name: decoys\n"
            "  ansible.builtin.debug:\n"
            "    msg: >-\n"
            "      docs 192.0.2.10 198.51.100.7 203.0.113.9\n"
            f"      networks {BLOCKS}\n"
            "      own dryvist.own.module declared dryvist.declared.module\n"
            "      web https://github.com/dryvist/ansible-collection-own\n"
            "      web https://example.com/dryvist.web.module dryvist.github.io\n"
            "      unit dryvist.agent.service image UBUNTU2404\n"
        ),
    }, galaxy="namespace: dryvist\nname: own\ndependencies:\n  \"dryvist.declared\": \">=1.0.0\"\ntags: []\n")
    result = _run(before, after)
    assert result.returncode == 0
    assert all((old, new) == (0, 0) for old, new in _counts(result.stdout).values())


def test_directory_without_collection_passes(tmp_path: Path) -> None:
    before, after = tmp_path / "before", tmp_path / "after"
    before.mkdir()
    _write(after / "roles" / "demo" / "tasks" / "main.yml", "- name: demo\n")
    result = _run(before, after)
    assert result.returncode == 0
    assert "no collection here" in result.stdout