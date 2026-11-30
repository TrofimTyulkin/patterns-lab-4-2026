from .geometry import Point
from .prototype_registry import PrototypeRegistry
from .shapes import Circle, Rectangle, Shape, TextLabel
from .style import DEFAULT_STYLE, Style, StyleFactory

__all__ = [
    "Point",
    "Style",
    "StyleFactory",
    "DEFAULT_STYLE",
    "Shape",
    "Circle",
    "Rectangle",
    "TextLabel",
    "PrototypeRegistry",
]
