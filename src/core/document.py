"""Core image document and layer data structures.

This module defines simple, extensible classes to represent a multi-layered
image document with undo/redo support. It is intentionally lightweight for
prototyping; performance and features will be expanded later.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional

from PIL import Image
import numpy as np
import os


@dataclass
class Layer:
    """A single layer in a document.

    ``data`` is stored as a NumPy array (H, W, 4) in RGBA order.  ``name`` is
    a human-readable identifier. ``opacity`` ranges 0.0-1.0 and ``visible``
    controls whether the layer participates in compositing.
    """

    data: np.ndarray
    name: str = "Layer"
    opacity: float = 1.0
    visible: bool = True

    @classmethod
    def from_image(cls, image: Image.Image, name: Optional[str] = None) -> "Layer":
        arr = np.array(image.convert("RGBA"))
        return cls(data=arr, name=name or "Layer")

    def to_image(self) -> Image.Image:
        return Image.fromarray(self.data, "RGBA")


class ImageDocument:
    """A document containing multiple layers with undo/redo.

    The composited result can be obtained via :meth:`flatten`.
    """

    def __init__(self):
        self.layers: List[Layer] = []
        self._history: List[List[Layer]] = []
        self._redo_stack: List[List[Layer]] = []

    def add_layer(self, layer: Layer, index: Optional[int] = None) -> None:
        self._snapshot()
        if index is None:
            self.layers.append(layer)
        else:
            self.layers.insert(index, layer)

    def remove_layer(self, index: int) -> Layer:
        self._snapshot()
        return self.layers.pop(index)

    def move_layer(self, old_index: int, new_index: int) -> None:
        self._snapshot()
        layer = self.layers.pop(old_index)
        self.layers.insert(new_index, layer)

    def flatten(self) -> Image.Image:
        if not self.layers:
            raise ValueError("Document has no layers")
        base = self.layers[0].data.astype(np.float32) / 255.0
        for layer in self.layers[1:]:
            if not layer.visible or layer.opacity == 0.0:
                continue
            top = layer.data.astype(np.float32) / 255.0
            alpha = top[..., 3:4] * layer.opacity
            base = alpha * top + (1 - alpha) * base
        # clip and convert back
        base = (base * 255).astype(np.uint8)
        return Image.fromarray(base, "RGBA")

    # new convenience methods
    def get_layer(self, index: int) -> Layer:
        """Return the layer at *index* (supports negative indexing)."""
        return self.layers[index]

    def resize(self, width: int, height: int, resample: int = Image.Resampling.LANCZOS) -> None:
        """Scale every layer in place to the given dimensions."""
        self._snapshot()
        for layer in self.layers:
            pil = Image.fromarray(layer.data, "RGBA")
            pil = pil.resize((width, height), resample)
            layer.data = np.array(pil)

    def crop(self, left: int, upper: int, right: int, lower: int) -> None:
        """Crop every layer to the given box (PIL-style)."""
        self._snapshot()
        for layer in self.layers:
            pil = Image.fromarray(layer.data, "RGBA")
            pil = pil.crop((left, upper, right, lower))
            layer.data = np.array(pil)

    def merge_layers(self, indices: list[int]) -> Layer:
        """Merge the layers at the specified indices and return the resulting layer.

        The original layers are removed and replaced by the new merged layer
        inserted at the first index in *indices*.
        """
        if not indices:
            raise ValueError("No indices provided for merge")
        sorted_idx = sorted(indices)
        base = self.layers[sorted_idx[0]]
        result = Layer(data=base.data.copy(), name=f"merged_{sorted_idx}")
        for idx in sorted_idx[1:]:
            other = self.layers[idx]
            if not other.visible or other.opacity == 0.0:
                continue
            top = other.data.astype(np.float32) / 255.0
            alpha = top[..., 3:4] * other.opacity
            base_arr = result.data.astype(np.float32) / 255.0
            comp = alpha * top + (1 - alpha) * base_arr
            result.data = (comp * 255).astype(np.uint8)
        # snapshot already taken above
        # remove in reverse order to keep indices valid
        for idx in sorted_idx[::-1]:
            self.layers.pop(idx)
        self.layers.insert(sorted_idx[0], result)
        return result

    @classmethod
    def from_file(cls, path: str) -> "ImageDocument":
        """Create a document by loading a single image from disk."""
        doc = cls()
        img = Image.open(path)
        layer = Layer.from_image(img, name=os.path.basename(path))
        doc.add_layer(layer)
        return doc

    def _snapshot(self) -> None:
        # shallow-copy layers list and elements to permit undo
        self._history.append([layer for layer in self.layers])
        self._redo_stack.clear()

    def undo(self) -> bool:
        if not self._history:
            return False
        self._redo_stack.append(self.layers)
        self.layers = self._history.pop()
        return True

    def redo(self) -> bool:
        if not self._redo_stack:
            return False
        self._history.append(self.layers)
        self.layers = self._redo_stack.pop()
        return True
