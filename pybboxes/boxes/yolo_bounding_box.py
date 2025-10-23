from typing import Tuple, Union

from pybboxes.boxes.base import BaseBoundingBox
from pybboxes.boxes.bbox import BoundingBox


class YoloBoundingBox(BaseBoundingBox):
    def __init__(
        self,
        x_c: float,
        y_c: float,
        w: float,
        h: float,
        image_size: Tuple[int, int],
        strict: bool = False,
    ):
        super(YoloBoundingBox, self).__init__(x_c, y_c, w, h, image_size=image_size, strict=strict)

    def _validate_values(self, *values):
        x_c, y_c, w, h = values
        if not 0 < w <= 1 or not 0 < h <= 1:
            raise ValueError("Given width and height must be in the range (0,1].")
        elif (
            not 0 <= x_c < 1
            or not 0 <= y_c < 1
            or not 0 <= x_c - w / 2 < x_c + w / 2 <= 1
            or not 0 <= y_c - h / 2 < y_c + h / 2 <= 1
        ):
            if self.strict:
                raise ValueError("Given bounding box values is out of bounds.")
            self._is_oob = True
        else:
            self._is_oob = False

    @classmethod
    def from_voc(
        cls,
        x_tl: int,
        y_tl: int,
        x_br: int,
        y_br: int,
        image_size: Tuple[int, int] = None,
        strict: bool = False,
    ) -> "YoloBoundingBox":
        if image_size is None:
            raise ValueError("YoloBounding box requires `image_size` to scale the box values.")
        image_width, image_height = image_size

        w = x_br - x_tl
        h = y_br - y_tl
        x_c = x_tl + w / 2
        y_c = y_tl + h / 2
        x_c /= image_width
        y_c /= image_height
        w /= image_width
        h /= image_height
        return cls(x_c, y_c, w, h, image_size=image_size, strict=strict)
