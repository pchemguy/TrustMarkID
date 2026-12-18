"""Shared image operations and inspection decisions."""

from contextlib import closing
from enum import Enum
from pathlib import Path

from PIL import Image

from .codec import (
    EncodingPlan,
    Identifier as Identifier,
    IdentifierError as IdentifierError,
    PayloadError,
    plan as plan,
    unpack,
)
from .images import ImageError as ImageError, load, save_new
from .model_p import ModelError as ModelError, ModelP


class InspectionStatus(Enum):
    NOT_DETECTED = "not-detected"
    INCOMPATIBLE = "incompatible"


Inspection = Identifier | InspectionStatus


def inspect_image(image: Image.Image, model: ModelP) -> Inspection:
    """Classify a borrowed image. The detection flag takes precedence."""
    result = model.decode(image)
    if not result.detected:
        return InspectionStatus.NOT_DETECTED
    if result.scheme is None:
        return InspectionStatus.INCOMPATIBLE
    try:
        return unpack(result.bits, result.scheme)
    except PayloadError:
        return InspectionStatus.INCOMPATIBLE


def inspect(source: Path) -> Inspection:
    with closing(load(source)) as image:
        return inspect_image(image, ModelP())


class VerificationError(Exception):
    """A completed output did not recover the requested identifier."""


def _save_and_inspect(output: Path, image: Image.Image, model: ModelP) -> Inspection:
    save_new(output, image)
    try:
        with closing(load(output)) as saved:
            return inspect_image(saved, model)
    except (ImageError, ModelError) as error:
        raise type(error)(f"{output} created, readback failed: {error}") from error


def embed(
    source: Path, output: Path, plan: EncodingPlan, *, strength: float = 1.5
) -> None:
    """Verify the type and value recovered from the file after closing it."""
    with closing(load(source)) as original:
        model = ModelP(scheme=plan.scheme)
        with closing(model.encode(original, plan.bits, strength=strength)) as marked:
            result = _save_and_inspect(output, marked, model)
    if result != plan.identifier:
        if result is InspectionStatus.NOT_DETECTED:
            cause = "no detection"
        elif result is InspectionStatus.INCOMPATIBLE:
            cause = "incompatible payload"
        else:
            cause = "identifier type or value mismatch"
        raise VerificationError(f"{output} created, verification failed: {cause}")


def remove(source: Path, output: Path) -> Inspection:
    """Attempt removal without decoding the source. Inspect the saved copy."""
    with closing(load(source)) as original:
        model = ModelP(remover=True)
        with closing(model.remove(original)) as result:
            return _save_and_inspect(output, result, model)
