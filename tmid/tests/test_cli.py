"""Command results and diagnostics."""

import json
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from PIL import Image

from tmid import operations as ops
from tmid.cli import main
from tmid.codec import Scheme
from tmid.model_p import Detection


@pytest.mark.parametrize(
    "args",
    [
        [],
        ["bad"],
        ["embed", "--dry-run", "img"],
        ["embed", "--dry-run", "img", ""],
        ["embed", "--dry-run", "img", "5", "extra"],
        ["embed", "img", "5"],
        ["embed", "--dry", "img", "1"],
        ["embed", "--dry-run", "img", "5", "--unknown"],
        *[
            ["embed", "--dry-run", "img", "42", "--strength", v]
            for v in ("0", "-1", "NaN", "inf", "1e500", "oops")
        ],
    ],
)
def test_invalid(args: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    assert main(args) == 2
    out, err = capsys.readouterr()
    assert not out and err


@pytest.mark.parametrize("args", [["-h"], ["embed", "--help"]])
def test_help(args: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    assert main(args) == 0
    out, err = capsys.readouterr()
    assert "usage: tmid" in out and not err


def test_maximum(capsys: pytest.CaptureFixture[str]) -> None:
    value = "18446744073709551615"
    assert main(["embed", "no.png", value, "--dry-run", "--strength", "0.8"]) == 0
    out, err = capsys.readouterr()
    assert not err and out.count("\n") == 1
    assert json.loads(out) == dict(
        identifier=value, encoding="UInt64", required_bits=68, scheme="BCH_4"
    )


@pytest.mark.parametrize(
    "state,code,stdout,stderr",
    [
        ("ok", 0, "42\n", ""),
        ("absent", 1, "", "not-detected\n"),
        ("bad", 1, "", "incompatible\n"),
        ("failure", 3, "", "weights"),
    ],
)
def test_read(
    state: str,
    code: int,
    stdout: str,
    stderr: str,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    from unittest.mock import Mock

    from tmid import operations as ops
    from tmid.codec import Kind

    inspect = Mock(
        return_value={
            "ok": ops.Identifier(Kind.UInt36, 42),
            "absent": ops.InspectionStatus.NOT_DETECTED,
            "bad": ops.InspectionStatus.INCOMPATIBLE,
        }.get(state)
    )
    if state == "failure":
        inspect.side_effect = ops.ModelError("weights")
    monkeypatch.setattr(ops, "inspect", inspect)
    assert main(["read", "example.png"]) == code
    output = capsys.readouterr()
    assert output.out == stdout
    if code == 3:
        assert stderr in output.err
    else:
        assert output.err == stderr


@pytest.mark.parametrize("status", [0, 1, 3])
def test_embed(
    status: int, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    from pathlib import Path
    from unittest.mock import Mock

    from tmid import operations as ops

    embed = Mock()
    if status == 1:
        embed.side_effect = ops.VerificationError(
            "out.png created, verification failed"
        )
    if status == 3:
        embed.side_effect = ops.ModelError("capacity")
    monkeypatch.setattr(ops, "embed", embed)
    assert (
        main(["embed", "in.png", "42", "-o", "out.png", "--strength", "0.8"]) == status
    )
    embed.assert_called_once_with(
        Path("in.png"), Path("out.png"), ops.plan("42"), strength=0.8
    )
    out, err = capsys.readouterr()
    assert out == ("verified\n" if status == 0 else "")
    assert bool(err) == bool(status)
    if status == 1:
        assert "out.png created" in err
    if status == 3:
        assert "capacity" in err


def test_early_rejection(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    from PIL import Image

    src, dst = tmp_path / "transparent.png", tmp_path / "copy.png"
    with Image.new("RGBA", (10, 10), (25, 40, 1, 0)) as im:
        im.save(src)
    assert main(["embed", str(src), "42", "-o", str(dst)]) == 3
    assert main(["embed", "missing", "18446744073709551616", "-o", str(dst)]) == 2
    assert not dst.exists()
    assert not capsys.readouterr().out


def test_copy_retained(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    from unittest.mock import MagicMock

    from PIL import Image

    from tmid import operations as ops
    from tmid.model_p import Detection

    source, dest = tmp_path / "source.png", tmp_path / "out.png"
    with Image.new("RGB", (20, 20), "green") as sample:
        sample.save(source)
    factory = MagicMock()
    monkeypatch.setattr(ops, "ModelP", factory)
    model = factory.return_value
    model.encode.side_effect = lambda im, *args, **kwargs: im.copy()
    model.decode.return_value = Detection(False, "", None)
    args = ["embed", str(source), "5", "-o", str(dest)]
    assert main(args) == 1
    out, err = capsys.readouterr()
    assert not out and str(dest) in err and "created" in err
    before = dest.read_bytes()
    assert main(args) == 3
    out, err = capsys.readouterr()
    assert not out and str(dest) in err and "not created" in err
    assert dest.read_bytes() == before and model.decode.call_count == 1
    dest.unlink()
    model.decode.side_effect = ops.ModelError("decode failure")
    assert main(args) == 3
    out, err = capsys.readouterr()
    assert not out and str(dest) in err and "created" in err and "decode failure" in err
    assert dest.is_file()


@pytest.mark.parametrize(
    "detected,hex_bits,known,status,read",
    [
        (False, "100000002A", True, "not-detected", None),
        (True, "100000002A", False, "incompatible", None),
        (True, "0000000000", True, "incompatible", None),
        (True, "900000002A", True, "incompatible", None),
        (True, "5000000000", True, "incompatible", None),
        (True, "100000002A", True, "compatible", "42"),
        (True, "24105C0000", True, "compatible", "007"),
        (True, "3820200000", True, "compatible", r"A\x00"),
    ],
)
@pytest.mark.parametrize("suffix", [".png", ".jpeg"])
def test_inspect_commands(
    suffix: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    detected: bool,
    hex_bits: str,
    known: bool,
    status: str,
    read: str | None,
) -> None:
    source = tmp_path / ("in" + suffix)
    with Image.new("RGB", (16, 16)) as im:
        im.save(source)
    factory = MagicMock()
    monkeypatch.setattr(ops, "ModelP", factory)
    decode = factory.return_value.decode
    decode.return_value = Detection(
        detected, f"{int(hex_bits, 16):040b}", Scheme.BCH_SUPER if known else None
    )
    assert main(["check", str(source)]) == 0
    assert capsys.readouterr() == (status + "\n", "")
    assert main(["read", str(source)]) == (1 if read is None else 0)
    assert capsys.readouterr() == (
        ("", status + "\n") if read is None else (read + "\n", "")
    )
    assert decode.call_count == 2
    decode.side_effect = ops.ModelError("weights missing")
    assert main(["check", str(source)]) == 3
    out, err = capsys.readouterr()
    assert not out and "weights missing" in err


@pytest.mark.parametrize(
    "value,printed",
    [(r"A\x00", r"A\\x00"), ("a\n\x1f\x7f ", r"a\x0A\x1F\x7F ")],
)
def test_printable_read(
    value: str,
    printed: str,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    from tmid.codec import Kind

    monkeypatch.setattr(ops, "inspect", lambda path: ops.Identifier(Kind.ASCII7, value))
    assert main(["read", "sample.png"]) == 0
    assert capsys.readouterr() == (printed + "\n", "")


@pytest.mark.parametrize(
    "flags,stored,kind,required,capacity,strength",
    [
        ([], "ACME_CO", "ASCII5", 40, 40, 1.5),
        (["--keep-dashes", "--strength", "0.8"], "ACME-CO", "ASCII6", 46, 61, 0.8),
        (["--case-sensitive"], "acme-co", "ASCII7", 54, 61, 1.5),
    ],
)
def test_embed_uses_preview(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    flags: list[str],
    stored: str,
    kind: str,
    required: int,
    capacity: int,
    strength: float,
) -> None:
    src, dest = tmp_path / "input.png", tmp_path / "copy.png"
    with Image.new("RGB", (16, 16)) as im:
        im.save(src)
    factory = MagicMock()
    monkeypatch.setattr(ops, "ModelP", factory)
    model = factory.return_value
    model.encode.side_effect = lambda im, *a, **kw: im.copy()
    args = ["embed", str(src), "acme-co", *flags]
    assert main([*args, "--dry-run"]) == 0
    preview, err = capsys.readouterr()
    assert not err and not factory.called
    assert json.loads(preview) == dict(
        identifier=stored,
        encoding=kind,
        required_bits=required,
        scheme=Scheme(capacity).name,
    )
    expected = ops.plan(
        "acme-co",
        case_sensitive="--case-sensitive" in flags,
        keep_dashes="--keep-dashes" in flags,
    )
    model.decode.return_value = Detection(True, expected.bits, expected.scheme)
    planner = MagicMock(wraps=ops.plan)
    monkeypatch.setattr(ops, "plan", planner)
    assert main([*args, "-o", str(dest)]) == 0
    assert capsys.readouterr() == ("verified\n", "")
    planner.assert_called_once()
    factory.assert_called_once_with(scheme=Scheme(capacity))
    model.encode.assert_called_once()
    assert model.encode.call_args.args[1] == expected.bits
    assert model.encode.call_args.kwargs == {"strength": strength}
    assert dest.is_file()


@pytest.mark.parametrize(
    "case,code,cause",
    [
        ("absent", 1, "no detection"),
        ("empty", 1, "incompatible"),
        ("selector", 1, "incompatible payload"),
        ("both", 1, "incompatible payload"),
        ("altered", 1, "mismatch"),
        ("inference", 3, "inference"),
        ("reopen", 3, "cannot reopen"),
    ],
)
def test_jpeg_failure(
    case: str,
    code: int,
    cause: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    src, dest = tmp_path / "original.png", tmp_path / "copy.Jpg"
    with Image.new("RGB", (24, 24), "blue") as im:
        im.save(src)
    original = ops.load

    def load(path: Path) -> Image.Image:
        if path == dest and case == "reopen":
            raise ops.ImageError("cannot reopen")
        return original(path)

    monkeypatch.setattr(ops, "load", load)
    factory = MagicMock()
    monkeypatch.setattr(ops, "ModelP", factory)
    model = factory.return_value
    encoded = Image.new("RGB", (24, 24), "red")
    model.encode.return_value = encoded

    def inspect(im: Image.Image) -> Detection:
        if im is encoded:
            return Detection(True, ops.plan("7").bits, Scheme.BCH_SUPER)
        if case == "inference":
            raise ops.ModelError("inference failure")
        if case in ("selector", "both"):
            # Recover the planned integer with one or both selector bits wrong.
            prefix = "1001" if case == "selector" else "1101"
            return Detection(True, prefix + f"{7:036b}", Scheme.BCH_SUPER)
        return Detection(
            case != "absent",
            "0" * 40 if case == "empty" else ops.plan("8").bits,
            Scheme.BCH_SUPER,
        )

    model.decode.side_effect = inspect
    assert main(["embed", str(src), "7", "-o", str(dest)]) == code
    out, err = capsys.readouterr()
    assert not out and str(dest) in err and "created" in err and cause in err
    model.encode.assert_called_once()
    assert model.decode.call_count == (0 if case == "reopen" else 1)
    with Image.open(dest) as copy:
        assert copy.format == "JPEG"
        copy.load()


@pytest.mark.parametrize(
    "case,code,printed",
    [
        ("absent", 0, "not-detected\n"),
        ("compatible", 1, "detected\n"),
        ("incompatible", 1, "detected\n"),
        ("selector", 1, "detected\n"),
        ("both", 1, "detected\n"),
        ("error", 3, ""),
        ("exists", 3, ""),
    ],
)
def test_remove_command(
    case: str,
    code: int,
    printed: str,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    src, dest = tmp_path / "input.png", tmp_path / "output.png"
    with Image.new("RGB", (16, 16), "green") as im:
        im.save(src)
    before = src.read_bytes()
    factory = MagicMock()
    monkeypatch.setattr(ops, "ModelP", factory)
    model = factory.return_value
    model.remove.side_effect = lambda im: im.copy()
    model.decode.return_value = Detection(
        case != "absent",
        {
            "incompatible": "0" * 40,
            "selector": f"{0x9000000007:040b}",
            "both": f"{0xD000000007:040b}",
        }.get(case, ops.plan("7").bits),
        Scheme.BCH_SUPER,
    )
    if case == "error":
        model.decode.side_effect = ops.ModelError("cannot decode")
    if case == "exists":
        dest.write_bytes(b"original")
    assert main(["remove", "-o", str(dest), str(src)]) == code
    out, err = capsys.readouterr()
    assert out == printed and dest.exists() and src.read_bytes() == before
    if case == "error":
        assert "cannot decode" in err and str(dest) in err and "created" in err
    elif case == "exists":
        assert (
            "not created" in err
            and str(dest) in err
            and dest.read_bytes() == b"original"
        )
    else:
        assert not err


def test_remove_parser(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["remove", "--help"]) == 0
    out, err = capsys.readouterr()
    assert "tmid remove" in out and "-o" in out and not err
    for args in (
        ["input"],
        ["-o", "output"],
        *[
            ["input", "-o", "output", *flags]
            for flags in (
                ["--dry-run"],
                ["--strength", "0.8"],
                ["--case-sensitive"],
                ["--keep-spaces"],
                ["--keep-dashes"],
                ["id"],
            )
        ],
    ):
        assert main(["remove", *args]) == 2
        out, err = capsys.readouterr()
        assert not out and err


@pytest.mark.parametrize("verb", ["check", "read"])
@pytest.mark.parametrize(
    "kind,value,status,scheme",
    [
        ("ASCII6", "007", "compatible", Scheme.BCH_SUPER),
        ("UInt64", 18446744073709551615, "compatible", Scheme.BCH_4),
        ("ASCII7", "a\n\\\x00", "compatible", Scheme.BCH_5),
        (None, None, "incompatible", Scheme.BCH_3),
        (None, None, "incompatible", None),
        (None, None, "not-detected", None),
    ],
)
def test_stats_json(
    verb: str,
    kind: str | None,
    value: int | str | None,
    status: str,
    scheme: Scheme | None,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    from tmid.codec import Kind
    from tmid.model_p import ReadStats

    limit = {
        Scheme.BCH_SUPER: 8,
        Scheme.BCH_5: 5,
        Scheme.BCH_4: 4,
        Scheme.BCH_3: 3,
        None: None,
    }[scheme]
    fields = dict(
        mean_abs_logit=9.25,
        p10_abs_logit=1.5,
        schema_min_abs_logit=0.75,
        corrected_bits=3 if limit else None,
        correction_capacity=limit,
        ecc_utilization=3 / limit if limit else None,
        reencoding_distance=11 if limit else None,
    )
    result = ops.Identifier(Kind[kind], value) if kind else ops.InspectionStatus(status)
    measured = MagicMock(return_value=(result, scheme, ReadStats(**fields)))
    monkeypatch.setattr(ops, "inspect_with_stats", measured)
    plain = MagicMock()
    monkeypatch.setattr(ops, "inspect", plain)
    args = ["--stats", "input.jpg"] if verb == "read" else ["input.jpg", "--stats"]
    assert main([verb, *args]) == int(verb == "read" and kind is None)
    measured.assert_called_once_with(Path("input.jpg"))
    plain.assert_not_called()
    out, err = capsys.readouterr()
    assert not err and out.endswith("\n") and out.count("\n") == 1
    expected = dict(status=status, scheme=scheme.name if scheme else None, stats=fields)
    if verb == "read":
        expected.update(identifier=str(value) if kind else None, encoding=kind)
    assert json.loads(out) == expected


@pytest.mark.parametrize("verb", ["check", "read"])
@pytest.mark.parametrize(
    "scheme,wrong,limit",
    [
        (Scheme.BCH_SUPER, "11", 8),
        (Scheme.BCH_5, "00", 5),
        (Scheme.BCH_4, "00", 4),
        (Scheme.BCH_3, "00", 3),
    ],
)
def test_selector_mismatch(
    verb: str,
    scheme: Scheme,
    wrong: str,
    limit: int,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    from tmid.model_p import ReadStats

    path = tmp_path / "mark.png"
    with Image.new("RGB", (16, 16)) as im:
        im.save(path)
    factory = MagicMock()
    monkeypatch.setattr(ops, "ModelP", factory)
    # A complete ASCII6 "007" field with an incorrect protected selector.
    bits = (wrong + "10" + "010000010000010111").ljust(scheme.capacity, "0")
    got = Detection(True, bits, scheme)
    model = factory.return_value
    model.decode.return_value = got
    model.decode_with_stats.return_value = (
        got,
        ReadStats(8, 3, 2, 1, limit, 1 / limit, 1),
    )
    read = verb == "read"
    assert main([verb, str(path)]) == int(read)
    assert capsys.readouterr() == (
        ("", "incompatible\n") if read else ("incompatible\n", "")
    )
    assert main([verb, "--stats", str(path)]) == int(read)
    out, err = capsys.readouterr()
    assert not err
    record = json.loads(out)
    assert record["status"] == "incompatible" and record["scheme"] == scheme.name
    assert record["stats"]["ecc_utilization"] == 1 / limit
    assert record["stats"]["reencoding_distance"] == 1
    if read:
        assert record["identifier"] is None and record["encoding"] is None
    else:
        assert set(record) == {"status", "scheme", "stats"}
    model.decode.assert_called_once()
    model.decode_with_stats.assert_called_once()


@pytest.mark.parametrize("verb", ["check", "read"])
def test_stats_errors(
    verb: str, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main([verb, "--stats", "absent.png"]) == 3
    out, err = capsys.readouterr()
    assert not out and "absent.png" in err
    measured = MagicMock(side_effect=ops.ModelError("statistics unavailable"))
    monkeypatch.setattr(ops, "inspect_with_stats", measured)
    assert main([verb, "sample.png", "--stats"]) == 3
    out, err = capsys.readouterr()
    assert not out and "statistics unavailable" in err


@pytest.mark.parametrize(
    "args",
    [
        ["--stats"],
        ["check", "--stat", "abc"],
        ["read", "--stats"],
        ["embed", "--dry-run", "abc", "7", "--stats"],
        ["remove", "--stats", "abc", "-o", "out.png"],
    ],
)
def test_stats_usage(args: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    assert main(args) == 2
    out, err = capsys.readouterr()
    assert not out and err
