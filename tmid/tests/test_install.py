import subprocess
from pathlib import Path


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


def test_preview(installed: tuple[Path, dict[str, str]], tmp_path: Path) -> None:
    import json

    script, env = installed
    dest = tmp_path / "keep.png"
    dest.write_bytes(b"keep")
    run = subprocess.run(
        [script, "embed", "--dry-run", "missing.png", "68719476736", "-o", dest],
        env=env,
        cwd=tmp_path,
        text=True,
        capture_output=True,
        check=True,
    )
    assert not run.stderr
    assert json.loads(run.stdout) == dict(
        identifier="68719476736", encoding="UInt64", required_bits=68, scheme="BCH_4"
    )
    assert dest.read_bytes() == b"keep" and not (tmp_path / "missing.png").exists()
