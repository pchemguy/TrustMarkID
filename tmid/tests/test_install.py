"""Exercise the wheel from a directory outside the source tree."""

import os
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def installed(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict[str, str]]:
    root = Path(__file__).resolve().parents[2]
    work = tmp_path_factory.mktemp("consumer")
    target = work / "site"
    subprocess.run(
        [
            sys.executable,
            "-m",
            "build",
            "--no-isolation",
            "--wheel",
            "--outdir",
            str(work),
            str(root),
        ],
        cwd=work,
        check=True,
    )
    (wheel,) = work.glob("tmid-*.whl")
    subprocess.run(
        [
            sys.executable,
            "-m",
            "pip",
            "install",
            "--no-deps",
            "--disable-pip-version-check",
            "--target",
            str(target),
            str(wheel),
        ],
        cwd=work,
        check=True,
    )
    script = target / ("Scripts/tmid.exe" if os.name == "nt" else "bin/tmid")
    assert script.is_file()
    assert (target / "tmid" / "__init__.py").is_file()
    env = dict(os.environ, PYTHONPATH=str(target), PYTHONNOUSERSITE="1")
    (target / "sitecustomize.py").write_text(
        "import sys, os\n"
        "def guard(event, args):\n"
        "    if event == 'import' and args[0] == 'trustmark': os._exit(97)\n"
        "sys.addaudithook(guard)\n",
        encoding="ascii",
    )
    return script, env


def test_help(installed: tuple[Path, dict[str, str]], tmp_path: Path) -> None:
    script, env = installed
    run = subprocess.run(
        [script, "--help"],
        env=env,
        cwd=tmp_path,
        text=True,
        capture_output=True,
        check=True,
    )
    assert "usage: tmid" in run.stdout
    assert not run.stderr
