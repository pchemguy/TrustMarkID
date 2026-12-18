"""Shared image operations and inspection decisions."""

from contextlib import closing
from enum import Enum, auto
from pathlib import Path

from PIL import Image

from .codec import (
    Identifier as Identifier,
    IdentifierError as IdentifierError,
    PayloadError,
    plan as plan,
    unpack,
)
from .images import ImageError as ImageError, load
from .model_p import ModelError as ModelError, ModelP


class InspectionStatus(Enum):
    NOT_DETECTED = auto()
    INCOMPATIBLE = auto()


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
