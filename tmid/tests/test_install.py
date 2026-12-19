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


def test_reference_previews(
    installed: tuple[Path, dict[str, str]], tmp_path: Path
) -> None:
    import json

    script, env = installed
    cases = [
        ('" acme-co "', [], "ACME_CO", "ASCII5", 40, "BCH_SUPER"),
        ("acme co", ["--keep-spaces"], "ACME CO", "ASCII6", 46, "BCH_5"),
        ("acme-co", ["--keep-dashes"], "ACME-CO", "ASCII6", 46, "BCH_5"),
        ("acme-7", [], "ACME-7", "ASCII6", 40, "BCH_SUPER"),
        ("Acme-Co", ["--case-sensitive"], "Acme-Co", "ASCII7", 54, "BCH_5"),
        ("A@", [], "A@", "ASCII5", 15, "BCH_SUPER"),
        ("007", [], "007", "ASCII6", 22, "BCH_SUPER"),
        ("68719476735", [], "68719476735", "UInt36", 40, "BCH_SUPER"),
        ("68719476736", [], "68719476736", "UInt64", 68, "BCH_4"),
        ("ABCDEFGHIJKLMN", [], "ABCDEFGHIJKLMN", "ASCII5", 75, "BCH_3"),
        ("-7", ["--"], "-7", "ASCII6", 16, "BCH_SUPER"),
    ]
    for raw, flags, value, kind, bits, scheme in cases:
        run = subprocess.run(
            [script, "embed", "--dry-run", *flags, "missing", raw],
            env=env,
            cwd=tmp_path,
            capture_output=True,
            text=True,
        )
        assert run.returncode == 0, run.stderr
        assert not run.stderr and run.stdout.count("\n") == 1
        assert json.loads(run.stdout) == dict(
            identifier=value, encoding=kind, required_bits=bits, scheme=scheme
        )
    for flags in (["--dry-run"], []):
        run = subprocess.run(
            [script, "embed", *flags, "missing", "012345678901", "-o", "out.png"],
            env=env,
            cwd=tmp_path,
            capture_output=True,
            text=True,
        )
        assert run.returncode == 2 and not run.stdout
        assert "76" in run.stderr and "75" in run.stderr
    assert not list(tmp_path.iterdir())


def test_installed_commands(
    installed: tuple[Path, dict[str, str]], tmp_path: Path
) -> None:
    script, env = installed
    for verb in ("check", "read", "embed", "remove"):
        run = subprocess.run(
            [script, verb, "--help"],
            env=env,
            cwd=tmp_path,
            capture_output=True,
            text=True,
        )
        assert run.returncode == 0 and not run.stderr
        assert "tmid " + verb in run.stdout
        assert ("--strength" in run.stdout) == (verb == "embed")
    for args, code, cause in [
        (["check", "missing.jpg"], 3, "missing.jpg"),
        (["read", "missing.jpg"], 3, "missing.jpg"),
        (["embed", "absent.jpg", "42"], 2, "-o"),
        (["remove", "bad.jpg", "-o", "out.png"], 3, "bad.jpg"),
        (["remove", "bad.jpg", "-o", "out.png", "--strength", "1.5"], 2, "--strength"),
    ]:
        run = subprocess.run(
            [script, *args], env=env, cwd=tmp_path, capture_output=True, text=True
        )
        assert run.returncode == code and not run.stdout and cause in run.stderr
    assert not list(tmp_path.iterdir())


def test_installed_stats_options(
    installed: tuple[Path, dict[str, str]], tmp_path: Path
) -> None:
    script, env = installed
    for verb in ("check", "read", "embed", "remove"):
        help_result = subprocess.run(
            [script, verb, "--help"],
            env=env,
            cwd=tmp_path,
            text=True,
            capture_output=True,
            check=True,
        )
        measured = verb in ("check", "read")
        assert ("--stats" in help_result.stdout) == measured
        assert (
            "re-encoding distance" in " ".join(help_result.stdout.split())
        ) == measured
        assert not help_result.stderr
    for argv, code, needle in [
        (["check", "--stats", "missing.png"], 3, "missing.png"),
        (["read", "missing.jpg", "--stats"], 3, "missing.jpg"),
        (["embed", "--stats", "--dry-run", "input", "42"], 2, "--stats"),
        (["remove", "input", "--stats", "-o", "out.png"], 2, "--stats"),
    ]:
        failed = subprocess.run(
            [script, *argv], env=env, cwd=tmp_path, text=True, capture_output=True
        )
        assert (
            failed.returncode == code and not failed.stdout and needle in failed.stderr
        )
    assert not list(tmp_path.iterdir())
