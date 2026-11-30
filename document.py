from __future__ import annotations

from models import Shape


class DrawingDocument:
    def __init__(self) -> None:
        self._shapes: list[Shape] = []

    def add(self, shape: Shape) -> None:
        self._shapes.append(shape)

    def remove(self, shape: Shape) -> None:
        self._shapes.remove(shape)

    def shapes(self) -> tuple[Shape, ...]:
        return tuple(self._shapes)

    def move_all(self, dx: float, dy: float) -> None:
        for shape in self._shapes:
            shape.move(dx, dy)

    def duplicate(self, shape: Shape, dx: float = 0, dy: float = 0) -> Shape:
        """Добавляет в документ копию фигуры, смещённую на (dx, dy)."""
        copy = shape.clone()
        copy.move(dx, dy)
        self.add(copy)
        return copy
