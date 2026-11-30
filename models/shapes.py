from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from .geometry import Point
from .style import DEFAULT_STYLE, Style


class Shape(ABC):
    """
    Общий интерфейс фигур. Метод clone() — операция прототипа:
    клиент получает копию, не зная конкретного класса фигуры.
    """

    style: Style

    @abstractmethod
    def move(self, dx: float, dy: float) -> None: ...

    @abstractmethod
    def clone(self) -> Shape:
        """
        Возвращает независимую копию фигуры.

        Внешнее состояние (координаты, размеры, текст) принадлежит копии,
        внутреннее (стиль-легковес) разделяется с оригиналом.
        """


@dataclass
class Circle(Shape):
    center: Point
    radius: float
    style: Style = DEFAULT_STYLE

    def move(self, dx: float, dy: float) -> None:
        self.center = Point(self.center.x + dx, self.center.y + dy)

    def clone(self) -> Circle:
        return Circle(self.center, self.radius, self.style)


@dataclass
class Rectangle(Shape):
    top_left: Point
    width: float
    height: float
    style: Style = DEFAULT_STYLE

    def move(self, dx: float, dy: float) -> None:
        self.top_left = Point(self.top_left.x + dx, self.top_left.y + dy)

    def clone(self) -> Rectangle:
        return Rectangle(self.top_left, self.width, self.height, self.style)


@dataclass
class TextLabel(Shape):
    position: Point
    text: str
    style: Style = DEFAULT_STYLE

    def move(self, dx: float, dy: float) -> None:
        self.position = Point(self.position.x + dx, self.position.y + dy)

    def clone(self) -> TextLabel:
        return TextLabel(self.position, self.text, self.style)
