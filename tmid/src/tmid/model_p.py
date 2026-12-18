"""The package's only interface to Adobe TrustMark."""

import os
from collections.abc import Iterator
from contextlib import contextmanager, redirect_stderr, redirect_stdout
from dataclasses import dataclass
from importlib import import_module

from PIL import Image

from .codec import Scheme


class ModelError(Exception):
    """Adobe initialization or inference failed."""


@dataclass(frozen=True, slots=True)
class Detection:
    detected: bool
    bits: str
    scheme: Scheme | None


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


class ModelP:
    """An instance belongs to one image command, including its verification."""

    def __init__(self, *, scheme: Scheme | None = None, remover: bool = False) -> None:
        with _model_call("initialization"):
            factory = import_module("trustmark").TrustMark
            self._versions = {getattr(factory.Encoding, s.name): s for s in Scheme}
            self._model = factory(
                model_type="P", use_ECC=True, loadRemover=False, verbose=False
            )
            if self._model.decoder is None:
                raise ValueError("missing decoder weights")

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
