"""The package's only interface to Adobe TrustMark."""

from __future__ import annotations

import os
from collections.abc import Iterator, Sequence
from contextlib import contextmanager, redirect_stderr, redirect_stdout
from dataclasses import dataclass
from importlib import import_module
from math import isfinite
from statistics import fmean, quantiles
from typing import TYPE_CHECKING

from PIL import Image

from .codec import Scheme

if TYPE_CHECKING:
    from torch import Tensor


class ModelError(Exception):
    """Adobe initialization or inference failed."""


@dataclass(frozen=True, slots=True)
class Detection:
    detected: bool
    bits: str
    scheme: Scheme | None


@dataclass(frozen=True, slots=True)
class ReadStats:
    """Signal magnitudes and BCH work for a single inference."""

    mean_abs_logit: float
    p10_abs_logit: float
    schema_min_abs_logit: float
    corrected_bits: int | None
    correction_capacity: int | None
    ecc_utilization: float | None
    reencoding_distance: int | None


def _summarize(
    scores: Sequence[float], bch: tuple[int, int, int] | None
) -> ReadStats:
    if len(scores) != 100 or not all(isfinite(x) for x in scores):
        raise ValueError("expected 100 finite decoder scores")
    magnitudes = [abs(x) for x in scores]
    if bch is None:
        used = capacity = utilization = distance = None
    else:
        used, capacity, distance = bch
        if capacity <= 0 or not 0 <= used <= capacity:
            raise ValueError("invalid correction count or capacity")
        utilization = used / capacity
    return ReadStats(
        fmean(magnitudes),
        quantiles(magnitudes, n=10, method="inclusive")[0],
        min(magnitudes[-2:]),
        used,
        capacity,
        utilization,
        distance,
    )


@contextmanager
def _model_call(operation: str) -> Iterator[None]:
    # Adobe prints progress even with verbose disabled. Reserve the CLI streams.
    try:
        with (
            open(os.devnull, "w") as sink,
            redirect_stdout(sink),
            redirect_stderr(sink),
        ):
            yield
    except Exception as e:
        raise ModelError(f"model P {operation} failed: {e}") from e


_CORRECTION_LIMIT = {
    Scheme.BCH_SUPER: 8,
    Scheme.BCH_5: 5,
    Scheme.BCH_4: 4,
    Scheme.BCH_3: 3,
}


def _reencoding_distance(
    packet: list[int], bits: str, scheme: Scheme, version: int
) -> int:
    """Count protected decisions that differ from the recovered codeword."""
    # Adobe pads and truncates inputs. Do not let it repair a malformed response.
    if len(bits) != scheme.capacity or set(bits) - {"0", "1"}:
        raise ValueError("invalid recovered binary payload")

    # Keep the active decoder state intact and preserve even incompatible frames.
    layer = import_module("trustmark.datalayer").DataLayer(
        100, verbose=False, encoding_mode=version
    )
    (encoded,) = layer.encode_binary([bits])
    if len(encoded) != 100 or any(bit not in (0, 1) for bit in encoded):
        raise ValueError("invalid re-encoded packet")
    reference = [int(bit) for bit in encoded]
    if (
        reference[: scheme.capacity] != [int(bit) for bit in bits]
        or reference[-2:] != packet[-2:]
    ):
        raise ValueError("re-encoded payload or scheme mismatch")
    return sum(a != b for a, b in zip(packet[:96], reference[:96], strict=True))


class ModelP:
    """An instance belongs to one image command, including its verification."""

    def __init__(self, *, scheme: Scheme | None = None, remover: bool = False) -> None:
        with _model_call("initialization"):
            factory = import_module("trustmark").TrustMark
            self._versions = {getattr(factory.Encoding, s.name): s for s in Scheme}
            self._scheme = scheme
            self._remover = remover
            options = (
                {"encoding_type": getattr(factory.Encoding, scheme.name)}
                if scheme
                else {}
            )
            self._model = factory(
                model_type="P",
                use_ECC=True,
                loadRemover=remover,
                verbose=False,
                **options,
            )
            if self._model.decoder is None:
                raise ValueError("missing decoder weights")
            if scheme is not None and self._model.encoder is None:
                raise ValueError("missing encoder weights")
            if remover and self._model.removal is None:
                raise ValueError("missing remover weights")

    def decode(self, image: Image.Image) -> Detection:
        """Leave malformed bit strings for inspection to classify."""
        with _model_call("decode"):
            result = self._model.decode(image, MODE="binary")
            if not isinstance(result, tuple) or len(result) != 3:
                raise ValueError("expected payload, detection flag and version")
            bits, flag, version = result
            if (
                not isinstance(bits, str)
                or type(flag) is not bool
                or type(version) is not int
            ):
                raise ValueError("invalid decode response types")
            return Detection(flag, bits, self._versions.get(version))

    def decode_with_stats(self, image: Image.Image) -> tuple[Detection, ReadStats]:
        """Observe the same 100 decisions that Adobe thresholds for this decode."""
        captures: list[list[float]] = []

        def capture(module: object, inputs: object, output: Tensor) -> None:
            if tuple(output.shape) != (1, 100):
                raise ValueError("expected decoder scores of shape (1, 100)")
            captures.append(output.detach().cpu().tolist()[0])

        with _model_call("read statistics"):
            handle = self._model.decoder.decoder.register_forward_hook(capture)
            try:
                result = self.decode(image)
            finally:
                handle.remove()
            if len(captures) != 1:
                raise ValueError("expected one decoder output")
            scores = captures[0]
            bch = None
            if result.detected and result.scheme is not None:
                bch = self._bch_stats(scores, result.bits, result.scheme)
            return result, _summarize(scores, bch)

    def _bch_stats(
        self, scores: list[float], bits: str, scheme: Scheme
    ) -> tuple[int, int, int]:
        # Ask Adobe which decoder handled this packet. Its decoder keys need
        # not match the version bits (notably for BCH_SUPER).
        packet = [int(x > 0) for x in scores]
        limit, _, _, decoder, version = self._model.ecc.raw_payload_split(packet)
        if (
            self._versions.get(version) is not scheme
            or limit != _CORRECTION_LIMIT[scheme]
        ):
            raise ValueError("inconsistent BCH scheme or correction capacity")
        locations = decoder.ECCstate.errloc
        if len(set(locations)) != len(locations):
            raise ValueError("duplicate BCH error locations")
        distance = _reencoding_distance(packet, bits, scheme, version)
        return len(locations), _CORRECTION_LIMIT[scheme], distance

    def encode(self, image: Image.Image, bits: str, *, strength: float) -> Image.Image:
        """Validate exact protected length before Adobe can truncate or pad."""
        with _model_call("encode"):
            scheme = self._scheme
            if (
                scheme is None
                or len(bits) != scheme.capacity
                or self._model.schemaCapacity() != scheme.capacity
            ):
                raise ValueError("protected payload capacity mismatch")
            result = self._model.encode(
                image, bits, MODE="binary", WM_STRENGTH=strength
            )
            if not isinstance(result, Image.Image) or result is image:
                raise ValueError("expected a separate encoded image")
            return result

    def remove(self, image: Image.Image) -> Image.Image:
        """Use the remover's own strength and leave the caller's image open."""
        with _model_call("removal"):
            if not self._remover:
                raise ValueError("remover was not requested")
            result = self._model.remove_watermark(image)
            if not isinstance(result, Image.Image) or result is image:
                raise ValueError("expected a separate image after removal")
            return result
