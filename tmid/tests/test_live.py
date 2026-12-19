"""Opt-in CPU/GPU checks. These may download Adobe weights."""

import os
import subprocess
from importlib.metadata import distribution
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

pytestmark = [
    pytest.mark.live,
    pytest.mark.timeout(300),
    pytest.mark.skipif(
        os.environ.get("TMID_LIVE") != "1",
        reason="set TMID_LIVE=1 to run Adobe inference",
    ),
]


def cover() -> Image.Image:
    """Synthetic 512-pixel test chart with gradients, edges and small features."""
    ramp = Image.linear_gradient("L").resize((512, 512))
    im = Image.merge(
        "RGB",
        (
            ramp,
            ramp.transpose(Image.Transpose.ROTATE_90),
            ramp.transpose(Image.Transpose.FLIP_TOP_BOTTOM),
        ),
    )
    draw = ImageDraw.Draw(im)
    for k in range(3, 245, 11):
        draw.ellipse(
            (256 - k, 256 - k, 256 + k, 256 + k), outline=(190, 80, k), width=3
        )
    return im


def _run(
    installed: tuple[Path, dict[str, str]], cwd: Path, *argv: str
) -> subprocess.CompletedProcess[str]:
    script, env = installed
    child = env.copy()
    child.pop("TMID_FORBID_MODEL")
    deps = str(distribution("trustmark").locate_file(""))
    child["PYTHONPATH"] += os.pathsep + deps
    return subprocess.run(
        [script, *argv], env=child, cwd=cwd, text=True, capture_output=True
    )


def invoke(installed: tuple[Path, dict[str, str]], cwd: Path, *argv: str) -> str:
    result = _run(installed, cwd, *argv)
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert not result.stderr
    return result.stdout


def test_independent_mark(
    installed: tuple[Path, dict[str, str]], tmp_path: Path
) -> None:
    from trustmark import TrustMark

    adobe = TrustMark(
        model_type="P",
        use_ECC=True,
        loadRemover=False,
        verbose=False,
        encoding_type=TrustMark.Encoding.BCH_SUPER,
    )
    bits = "0001" + "0" * 30 + "101010"
    with (
        cover() as im,
        adobe.encode(im, bits, MODE="binary", WM_STRENGTH=1.5) as marked,
    ):
        marked.save(tmp_path / "adobe42.png")
    assert invoke(installed, tmp_path, "read", "adobe42.png") == "42\n"


@pytest.mark.parametrize("value", ["68719476735", "68719476736"])
def test_integer_copies(
    installed: tuple[Path, dict[str, str]],
    tmp_path: Path,
    value: str,
    capsys: pytest.CaptureFixture[str],
) -> None:
    from tmid.cli import main

    source = tmp_path / "original.png"
    dest = tmp_path / (value + ".png")
    with cover() as original:
        original.save(source)
    before = source.read_bytes()
    assert main(["embed", str(source), value, "-o", str(dest)]) == 0
    out, err = capsys.readouterr()
    assert (out, err) == ("verified\n", "")
    assert source.read_bytes() == before
    assert invoke(installed, tmp_path, "read", str(dest)) == value + "\n"

    from trustmark import TrustMark

    adobe = TrustMark(model_type="P", use_ECC=True, loadRemover=False, verbose=False)
    with Image.open(dest) as marked:
        bits, detected, version = adobe.decode(marked, MODE="binary")
    expected = {
        "68719476735": (0, "0001" + "1" * 36),
        "68719476736": (2, "1001" + f"{1 << 36:064b}"),
    }
    assert detected and (version, bits) == expected[value]


@pytest.mark.parametrize(
    "raw,flags,stored,scheme",
    [
        ("007", [], "007", "BCH_SUPER"),
        ("A@", [], "A@", "BCH_SUPER"),
        ("acme-co", [], "ACME_CO", "BCH_SUPER"),
        ("acme-co", ["--keep-dashes", "--strength", "0.8"], "ACME-CO", "BCH_5"),
        ("Acme-Co", ["--case-sensitive"], "Acme-Co", "BCH_5"),
        ("ABCDEFGHIJKLMN", [], "ABCDEFGHIJKLMN", "BCH_3"),
        ("ABCDEFGHIJKL", [], "ABCDEFGHIJKL", "BCH_4"),
    ],
)
def test_text_copies(
    installed: tuple[Path, dict[str, str]],
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    raw: str,
    flags: list[str],
    stored: str,
    scheme: str,
) -> None:
    import json

    from tmid.cli import main

    source, dest = tmp_path / "input.png", tmp_path / "marked.png"
    with cover() as original:
        original.save(source)
    before = source.read_bytes()
    args = ["embed", str(source), raw, *flags]
    assert main([*args, "--dry-run"]) == 0
    out, err = capsys.readouterr()
    preview = json.loads(out)
    assert not err and (preview["identifier"], preview["scheme"]) == (stored, scheme)
    assert main([*args, "-o", str(dest)]) == 0
    assert capsys.readouterr() == ("verified\n", "")
    assert source.read_bytes() == before
    assert (
        invoke(installed, tmp_path, "read", str(dest)) == preview["identifier"] + "\n"
    )


@pytest.mark.parametrize(
    "version,scheme,capacity", [(2, "BCH_4", 4), (0, "BCH_SUPER", 8)]
)
def test_installed_selector_mismatch(
    installed: tuple[Path, dict[str, str]],
    tmp_path: Path,
    version: int,
    scheme: str,
    capacity: int,
) -> None:
    """Require a real positive BCH decode with one or both selectors wrong."""
    import json

    from trustmark import TrustMark

    adobe = TrustMark(
        model_type="P",
        use_ECC=True,
        loadRemover=False,
        verbose=False,
        encoding_type=TrustMark.Encoding.BCH_SUPER,
    )
    if version == 2:
        source = Path(__file__).parent / "fixtures" / "parity-mismatch.png"
        expected = "0010" + f"{1 << 36:064b}"
    else:
        # Valid ASCII6 "007" field, but ss=11 in a packet whose version ends in 00.
        source = tmp_path / "double-mismatch.png"
        expected = f"{0xE4105C0000:040b}"
        with (
            cover() as im,
            adobe.encode(im, expected, MODE="binary", WM_STRENGTH=1.5) as marked,
        ):
            marked.save(source)
    before = source.read_bytes()
    with Image.open(source) as im:
        bits, detected, selected = adobe.decode(im, MODE="binary")
    assert detected and selected == version and bits == expected
    assert invoke(installed, tmp_path, "check", str(source)) == "incompatible\n"
    result = _run(installed, tmp_path, "read", "--stats", str(source))
    assert result.returncode == 1 and not result.stderr
    record = json.loads(result.stdout)
    assert record["status"] == "incompatible" and record["scheme"] == scheme
    assert record["identifier"] is None and record["encoding"] is None
    assert record["stats"]["correction_capacity"] == capacity
    assert type(record["stats"]["reencoding_distance"]) is int
    assert record["stats"]["reencoding_distance"] == record["stats"]["corrected_bits"]
    assert source.read_bytes() == before


def test_jpeg_inspection(
    installed: tuple[Path, dict[str, str]],
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    from tmid.cli import main

    fixtures = Path(__file__).parent / "fixtures"
    marked, plain = tmp_path / "marked.jpg", tmp_path / "unmarked.jpg"
    with Image.open(fixtures / "adobe42.png") as sample:
        sample.save(marked, quality=95, subsampling=0)
    with cover() as chart:
        chart.save(plain, quality=95, subsampling=0)
    for path, status, read in [
        (marked, "compatible", "42"),
        (plain, "not-detected", None),
        (fixtures / "007.png", "compatible", "007"),
        (fixtures / "68719476735.png", "compatible", "68719476735"),
    ]:
        before = path.read_bytes()
        assert main(["check", str(path)]) == 0
        assert capsys.readouterr() == (status + "\n", "")
        if read is None:
            assert main(["read", str(path)]) == 1
            assert capsys.readouterr() == ("", "not-detected\n")
        else:
            assert invoke(installed, tmp_path, "read", str(path)) == read + "\n"
        assert path.read_bytes() == before


def test_oriented_copy(installed: tuple[Path, dict[str, str]], tmp_path: Path) -> None:
    source, dest = tmp_path / "rotated.jpg", tmp_path / "upright.png"
    exif = Image.Exif()
    exif[274] = 6
    exif[270] = "source metadata"
    with cover() as image, image.resize((600, 400)) as wide:
        wide.save(source, quality=95, exif=exif)
    before = source.read_bytes()
    assert (
        invoke(installed, tmp_path, "embed", source.name, "A@", "-o", dest.name)
        == "verified\n"
    )
    assert source.read_bytes() == before
    with Image.open(dest) as copy:
        assert copy.mode == "RGB" and copy.format == "PNG"
        assert copy.size == (400, 600) and not copy.getexif()
        # The blue top edge of the original becomes the right edge after rotation.
        assert copy.getpixel((380, 20))[2] > 190
        assert copy.getpixel((20, 20))[2] < 65
    assert invoke(installed, tmp_path, "read", dest.name) == "A@\n"


@pytest.mark.parametrize("suffix,copy", [(".png", "copy.JPEG"), (".jpg", "copy.JpG")])
def test_jpeg_writes(
    installed: tuple[Path, dict[str, str]], tmp_path: Path, suffix: str, copy: str
) -> None:
    source = tmp_path / ("input" + suffix)
    with cover() as im:
        im.save(source)
    before = source.read_bytes()
    assert (
        invoke(installed, tmp_path, "embed", source.name, "007", "-o", copy)
        == "verified\n"
    )
    assert source.read_bytes() == before
    with Image.open(tmp_path / copy) as saved:
        assert saved.format == "JPEG" and saved.mode == "RGB"
        assert saved.size == (512, 512) and not saved.getexif()
    assert invoke(installed, tmp_path, "check", copy) == "compatible\n"
    assert invoke(installed, tmp_path, "read", copy) == "007\n"


def test_adobe_remover() -> None:
    from contextlib import closing

    from tmid import operations as ops
    from tmid.codec import Identifier, Kind
    from tmid.model_p import ModelP

    model = ModelP(remover=True)
    path = Path(__file__).parent / "fixtures" / "adobe42.png"
    with closing(ops.load(path)) as original:
        before = original.tobytes()
        assert ops.inspect_image(original, model) == Identifier(Kind.UInt36, 42)
        with closing(model.remove(original)) as result:
            assert result is not original and result.size == original.size
            assert result.mode == "RGB" and result.tobytes() != before
            after = ops.inspect_image(result, model)
            assert isinstance(after, (Identifier, ops.InspectionStatus))
            print("Removal inspection", after)
        assert original.tobytes() == before
    for image in (original, result):
        with pytest.raises(ValueError):
            image.getpixel((0, 0))


@pytest.mark.parametrize("suffix", [".png", ".jpg"])
def test_saved_removal(
    installed: tuple[Path, dict[str, str]], tmp_path: Path, suffix: str
) -> None:
    from PIL import ImageChops

    source = Path(__file__).parent / "fixtures" / ("007" + suffix)
    dest = tmp_path / ("removed" + suffix)
    before = source.read_bytes()
    assert invoke(installed, tmp_path, "read", str(source)) == "007\n"
    attempt = _run(installed, tmp_path, "remove", str(source), "-o", str(dest))
    assert not attempt.stderr, attempt.stderr
    assert source.read_bytes() == before
    with Image.open(dest) as result, Image.open(source) as original:
        assert result.size == original.size and result.mode == "RGB"
        with ImageChops.difference(original, result) as delta:
            assert delta.getbbox() is not None
    status = invoke(installed, tmp_path, "check", str(dest))
    assert status in {"compatible\n", "incompatible\n", "not-detected\n"}
    expected = (
        (0, "not-detected\n") if status == "not-detected\n" else (1, "detected\n")
    )
    assert (attempt.returncode, attempt.stdout) == expected
    print(
        source.name,
        attempt.returncode,
        attempt.stdout.strip(),
        "independent check",
        status.strip(),
    )


def test_stats_packets() -> None:
    """Inject known decisions before Adobe's real correction step."""
    from contextlib import closing

    import torch
    from trustmark.datalayer import DataLayer

    from tmid.codec import Scheme
    from tmid.images import load
    from tmid.model_p import ModelP

    model = ModelP()
    head = model._model.decoder.decoder
    source = Path(__file__).parent / "fixtures" / "007.png"
    with closing(load(source)) as im:
        # A real PNG with a known codeword exercises capture without substitution.
        got, stats = model.decode_with_stats(im)
        assert (
            got == model.decode(im) and got.detected and stats.correction_capacity == 8
        )
        for version, (scheme, limit) in enumerate(
            zip(Scheme, (8, 5, 4, 3), strict=True)
        ):
            bits = "10" * (scheme.capacity // 2) + "1" * (scheme.capacity % 2)
            original = DataLayer(100, False, version).encode_binary([bits])[0]
            packet = original.copy()
            # Two protected errors plus both ignored version positions.
            flips = [1, scheme.capacity + 1, 96, 97]
            packet[flips] = 1 - packet[flips]
            logits = torch.tensor(
                [float((2 * bit - 1) * (i + 1)) for i, bit in enumerate(packet)]
            ).unsqueeze(0)
            with head.register_forward_hook(lambda m, x, y, values=logits: values):
                result, stats = model.decode_with_stats(im)
            assert result.detected and result.bits == bits and result.scheme is scheme
            assert (
                stats.corrected_bits,
                stats.correction_capacity,
                stats.ecc_utilization,
            ) == (2, limit, 2 / limit)
            assert (
                stats.mean_abs_logit == 50.5
                and stats.p10_abs_logit == pytest.approx(10.9)
            )
            assert stats.reencoding_distance == 2
            assert stats.schema_min_abs_logit == 99
        assert model.decode(im) == got


def test_installed_stats(
    installed: tuple[Path, dict[str, str]], tmp_path: Path
) -> None:
    """Compare installed JSON against separately captured scores and known bits."""
    import json

    import numpy as np
    from trustmark import TrustMark

    adobe = TrustMark(
        model_type="P",
        use_ECC=True,
        loadRemover=False,
        verbose=False,
        encoding_type=TrustMark.Encoding.BCH_SUPER,
    )
    original_bits = f"{0x24105C0000:040b}"
    original = adobe.ecc.encode_binary([original_bits])[0]
    source = Path(__file__).parent / "fixtures" / "007.png"
    compressed = tmp_path / "recompressed.jpg"
    with Image.open(source) as im:
        im.save(compressed, quality=20)
    plain = tmp_path / "unmarked.png"
    with cover() as im:
        im.save(plain)

    def capture(module: object, inputs: object, output: object) -> None:
        observed.append(output.detach().cpu().numpy()[0].copy())

    for path, verb in [(source, "check"), (compressed, "read"), (plain, "read")]:
        observed = []
        with (
            Image.open(path) as im,
            adobe.decoder.decoder.register_forward_hook(capture),
        ):
            bits, detected, version = adobe.decode(im, MODE="binary")
        (raw,) = observed
        result = _run(installed, tmp_path, verb, "--stats", str(path))
        assert not result.stderr and result.stdout.count("\n") == 1
        record = json.loads(result.stdout)
        stats = record["stats"]
        assert len(stats) == 7
        if detected:
            from trustmark.datalayer import DataLayer

            layer = DataLayer(100, verbose=False, encoding_mode=version)
            reference = layer.encode_binary([bits])[0]
            distance = int(np.count_nonzero((raw[:96] > 0) != reference[:96]))
            assert stats["reencoding_distance"] == distance
        else:
            assert stats["reencoding_distance"] is None
        values = np.abs(raw.astype(np.float64))
        assert stats["mean_abs_logit"] == pytest.approx(float(values.mean()), abs=1e-5)
        assert stats["p10_abs_logit"] == pytest.approx(
            float(np.percentile(values, 10)), abs=1e-5
        )
        assert stats["schema_min_abs_logit"] == pytest.approx(
            float(min(values[-2:])), abs=1e-5
        )
        if path == plain:
            assert not detected and result.returncode == 1
            assert record["status"] == "not-detected" and record["identifier"] is None
            assert record["scheme"] is None
            assert all(
                stats[key] is None
                for key in ("corrected_bits", "correction_capacity", "ecc_utilization")
            )
        else:
            if path == compressed and (
                not detected or version != 0 or bits != original_bits
            ):
                # Destructive compression can change the result across platforms.
                assert (
                    record["status"]
                    == invoke(installed, tmp_path, "check", str(path)).strip()
                )
                assert result.returncode == int(record["status"] != "compatible")
                continue
            assert detected and bits == original_bits and version == 0
            assert result.returncode == 0 and record["status"] == "compatible"
            assert record["scheme"] == "BCH_SUPER"
            if verb == "check":
                assert "identifier" not in record and "encoding" not in record
            else:
                assert record["identifier"] == "007" and record["encoding"] == "ASCII6"
            differences = int(np.count_nonzero((raw[:96] > 0) != original[:96]))
            assert stats["reencoding_distance"] == differences
            assert stats["corrected_bits"] == differences
            assert stats["correction_capacity"] == 8
            assert stats["ecc_utilization"] == differences / 8


def test_adobe_bch_validation() -> None:
    """Reject unmarked controls that triggered invalid BCH successes."""
    import numpy as np
    from trustmark.datalayer import DataLayer

    # The protected 96 bits come from the BCH validation report. Only the
    # low two version bits select the decoder. All four reads used BCH_3.
    invalid = (
        # Independent run 1, 0681.png (data alignment padding changed).
        "111110000110001110100011100000000111001000000111"
        "100101100000000011001111001000110101110000101100",
        # Independent run 3, 0769.jpg (two roots required, none found).
        "111110011010010010100111010111011111010001001001"
        "110011110000101011111110001011111111100101100100",
        # Independent run 6, 0428.png (two roots required, none found).
        "111110000011110111111010010111101111001100010101"
        "100011100000101111011100001110010101110000101000",
        # Independent run 7, 0132.jpg (two roots required, none found).
        "110000001111001100110111110000001110010100011101"
        "101111010010111111000011011110000011100011110110",
    )
    decoder = DataLayer(100, verbose=False, encoding_mode=3)
    packets = np.array([[int(c) for c in raw + "0011"] for raw in invalid])
    results = decoder.decode_bitstream(packets, MODE="binary")
    assert [(flag, mode) for _, flag, mode in results] == [(False, 3)] * 4

    # A blanket rejection of an unaligned message would lose real marks.
    for mode, size in enumerate((40, 61, 68, 75)):
        data = "1" * size
        packet = DataLayer(100, False, mode).encode_binary([data])
        packet[0, [0, 95]] = 1 - packet[0, [0, 95]]
        assert decoder.decode_bitstream(packet, MODE="binary") == [(data, True, mode)]
