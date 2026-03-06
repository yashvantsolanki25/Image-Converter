import pytest

from src.core.document import Layer, ImageDocument
from PIL import Image
import numpy as np


def create_test_layer(w=10, h=10, color=(255, 0, 0, 128)):
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[..., 0] = color[0]
    arr[..., 1] = color[1]
    arr[..., 2] = color[2]
    arr[..., 3] = color[3]
    return Layer(data=arr, name="test")


def test_add_and_flatten():
    doc = ImageDocument()
    layer1 = create_test_layer(2, 2, (255, 0, 0, 255))
    layer2 = create_test_layer(2, 2, (0, 255, 0, 255))
    doc.add_layer(layer1)
    doc.add_layer(layer2)
    result = doc.flatten()
    # top layer should overwrite
    vals = np.array(result)
    assert (vals[0, 0, :3] == [0, 255, 0]).all()


def test_undo_redo():
    doc = ImageDocument()
    doc.add_layer(create_test_layer())
    assert len(doc.layers) == 1
    doc.add_layer(create_test_layer())
    assert len(doc.layers) == 2
    assert doc.undo()
    assert len(doc.layers) == 1
    assert doc.redo()
    assert len(doc.layers) == 2


def test_visibility_opacity():
    doc = ImageDocument()
    red = create_test_layer(1, 1, (255, 0, 0, 255))
    green = create_test_layer(1, 1, (0, 255, 0, 255))
    green.opacity = 0.5
    doc.add_layer(red)
    doc.add_layer(green)
    result = doc.flatten()
    pixel = np.array(result)[0, 0]
    # should be half blend
    assert pixel[0] < 255 and pixel[1] > 0


def test_resize_and_crop():
    # create a simple 4x4 document and resize/crop
    doc = ImageDocument()
    layer = create_test_layer(4, 4, (10, 20, 30, 255))
    doc.add_layer(layer)
    doc.resize(2, 2)
    assert doc.layers[0].data.shape[:2] == (2, 2)
    doc.crop(0, 0, 1, 1)
    assert doc.layers[0].data.shape[:2] == (1, 1)


def test_merge_layers():
    doc = ImageDocument()
    red = create_test_layer(2, 2, (255, 0, 0, 255))
    green = create_test_layer(2, 2, (0, 255, 0, 128))
    blue = create_test_layer(2, 2, (0, 0, 255, 255))
    doc.add_layer(red)
    doc.add_layer(green)
    doc.add_layer(blue)
    merged = doc.merge_layers([0, 2])
    assert len(doc.layers) == 2
    assert merged.name.startswith("merged_")


def test_from_file(tmp_path):
    # write a tiny PNG and load
    arr = np.zeros((3, 3, 4), dtype=np.uint8)
    arr[..., 0] = 123
    img = Image.fromarray(arr, "RGBA")
    p = tmp_path / "img.png"
    img.save(str(p))
    doc = ImageDocument.from_file(str(p))
    assert len(doc.layers) == 1
    assert doc.layers[0].name == "img.png"
