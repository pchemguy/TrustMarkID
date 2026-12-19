"""Check installed requirements and the development experiment launcher."""

import json
import os
import subprocess
import sys
from importlib.metadata import distributions
from pathlib import Path

import pytest

TOOL = Path(__file__).resolve().parents[2] / "tools" / "record_trustmark.py"
ORIGIN = "https://github.com/adobe/trustmark.git"
PIN = "4c60b9fdb4125fca3001f0803e6890a6b55371ac"
COMMIT = "b0" * 20


def test_wheel_dependency(installed: tuple[Path, dict[str, str]]) -> None:
    _, env = installed
    package = next(
        d for d in distributions(path=[env["PYTHONPATH"]]) if d.name == "tmid"
    )
    refs = [
        s.replace(" ", "") for s in package.requires or () if s.startswith("trustmark")
    ]
    assert refs == [f"trustmark@git+{ORIGIN}@{PIN}#subdirectory=python"]


def record(
    path: Path,
    *args: str,
    url: str = ORIGIN,
    commit: str = COMMIT,
    subdir: str = "python",
    vcs: str = "git",
    revision: str | None = "main",
    metadata: bool = True,
) -> subprocess.CompletedProcess[str]:
    dist = path / "trustmark-0.9.2.dist-info"
    dist.mkdir(exist_ok=True)
    (dist / "METADATA").write_text("Name: trustmark\nVersion: 0.9.2\n")
    if metadata:
        data = {
            "url": url,
            "subdirectory": subdir,
            "vcs_info": {
                "vcs": vcs,
                "commit_id": commit,
                "requested_revision": revision,
            },
        }
        (dist / "direct_url.json").write_text(json.dumps(data))
    return subprocess.run(
        [sys.executable, "-S", str(TOOL), "record.json", *args],
        cwd=path,
        env=dict(os.environ, PYTHONPATH=str(path)),
        text=True,
        capture_output=True,
    )


def test_record_before_launch(tmp_path: Path) -> None:
    (tmp_path / "run.py").write_text(
        "import sys, pathlib\n"
        "assert pathlib.Path('record.json').is_file()\n"
        "print(sys.executable, sys.argv[1:])\n"
        "sys.exit(7)\n"
    )
    run = record(
        tmp_path,
        "run.py",
        "--sample",
        "two words",
        url="https://user:ignored@github.com/adobe/trustmark.git",
    )
    assert run.returncode == 7 and run.stderr == ""
    assert run.stdout.strip() == f"{sys.executable} ['--sample', 'two words']"
    output = tmp_path / "record.json"
    assert json.loads(output.read_text()) == {
        "version": "0.9.2",
        "commit_id": COMMIT,
        "requested_revision": "main",
    }
    before = output.read_bytes()
    again = record(tmp_path, "run.py", commit=PIN)
    assert again.returncode != 0 and again.stderr and not again.stdout
    assert output.read_bytes() == before


def test_record_only(tmp_path: Path) -> None:
    result = record(tmp_path, revision=None)
    assert result.returncode == 0 and result.stderr == ""
    assert json.loads((tmp_path / "record.json").read_text()) == {
        "version": "0.9.2",
        "commit_id": COMMIT,
        "requested_revision": None,
    }


@pytest.mark.parametrize(
    "options",
    [
        {"metadata": False},
        {"vcs": "other"},
        {"url": "https://github.com/fork/trustmark.git"},
        {"url": "https://github.com.example.org/adobe/trustmark.git"},
        {"subdir": "python-hailo"},
        {"commit": "ab01234"},
        {"commit": "z" * 40},
    ],
)
def test_unverified_origin(tmp_path: Path, options: dict) -> None:
    (tmp_path / "run.py").write_text("open('ran', 'w').close()\n")
    result = record(tmp_path, "run.py", **options)
    assert result.returncode != 0 and "TrustMark Git" in result.stderr
    assert not (tmp_path / "record.json").exists()
    assert not (tmp_path / "ran").exists()
