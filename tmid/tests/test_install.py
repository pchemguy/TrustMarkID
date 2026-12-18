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


def test_release_inventory(tmp_path: Path) -> None:
    """All uploads are forbidden, including extensionless and hidden files."""
    import sys

    check = Path(__file__).resolve().parents[2] / "tools/check_release.py"
    cmd = [sys.executable, str(check), "--directory", str(tmp_path)]
    assert subprocess.run(cmd).returncode == 0
    for name in ("tmid-v0.1.0", "sample", "a.tar.gz", ".hidden"):
        entry = tmp_path / name
        entry.touch()
        result = subprocess.run(cmd, capture_output=True, text=True)
        assert result.returncode and name in result.stderr
        entry.unlink()
    (tmp_path / "folder").mkdir()
    assert subprocess.run(cmd, capture_output=True).returncode != 0
    for value, success in [
        ("[]", True),
        ('["a"]', False),
        ("null", False),
        ("{}", False),
    ]:
        assert (
            subprocess.run(
                cmd[:2] + ["--assets", value], capture_output=True
            ).returncode
            == 0
        ) == success
