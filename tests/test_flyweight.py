from dataclasses import FrozenInstanceError

import pytest

from models import DEFAULT_STYLE, Circle, Point, Rectangle, StyleFactory


def test_factory_returns_same_object_for_equal_params() -> None:
    styles = StyleFactory()

    first = styles.get(stroke="navy", fill="lightblue", stroke_width=2)
    second = styles.get(stroke="navy", fill="lightblue", stroke_width=2)

    assert first is second


def test_factory_returns_different_objects_for_different_params() -> None:
    styles = StyleFactory()

    blue = styles.get(fill="blue")
    red = styles.get(fill="red")

    assert blue is not red
    assert len(styles) == 3  # default + blue + red


def test_default_style_is_shared_with_shapes_created_without_style() -> None:
    styles = StyleFactory()

    circle = Circle(Point(0, 0), 1)
    rectangle = Rectangle(Point(0, 0), 1, 1)

    assert styles.get() is DEFAULT_STYLE
    assert circle.style is rectangle.style is DEFAULT_STYLE


def test_style_is_immutable() -> None:
    style = StyleFactory().get(fill="blue")

    with pytest.raises(FrozenInstanceError):
        style.fill = "red"  # type: ignore[misc]


def test_derive_returns_shared_style_and_keeps_base_unchanged() -> None:
    styles = StyleFactory()
    base = styles.get(stroke="navy", fill="lightblue")

    derived = styles.derive(base, fill="orange")

    assert base.fill == "lightblue"
    assert derived.fill == "orange"
    assert derived.stroke == "navy"
    assert derived is styles.get(stroke="navy", fill="orange")


def test_many_shapes_share_one_style_object() -> None:
    styles = StyleFactory()

    shapes = [
        Circle(Point(i, i), 1, styles.get(stroke="navy", fill="lightblue"))
        for i in range(1000)
    ]

    assert len({id(shape.style) for shape in shapes}) == 1
    assert len(styles) == 2  # default + navy/lightblue
