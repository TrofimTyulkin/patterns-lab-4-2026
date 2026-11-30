import pytest

from document import DrawingDocument
from models import (
    Circle,
    Point,
    PrototypeRegistry,
    Rectangle,
    Shape,
    StyleFactory,
    TextLabel,
)

STYLES = StyleFactory()

SHAPES = [
    Circle(Point(1, 2), 3, STYLES.get(fill="red")),
    Rectangle(Point(10, 20), 5, 6, STYLES.get(fill="green")),
    TextLabel(Point(5, 5), "Hello", STYLES.get(font_family="serif")),
]


@pytest.mark.parametrize("original", SHAPES, ids=lambda shape: type(shape).__name__)
def test_clone_is_equal_but_separate_object_of_same_type(original: Shape) -> None:
    copy = original.clone()

    assert copy is not original
    assert type(copy) is type(original)
    assert copy == original


@pytest.mark.parametrize("original", SHAPES, ids=lambda shape: type(shape).__name__)
def test_moving_clone_does_not_move_original(original: Shape) -> None:
    snapshot = original.clone()

    copy = original.clone()
    copy.move(100, 100)

    assert original == snapshot
    assert copy != original


@pytest.mark.parametrize("original", SHAPES, ids=lambda shape: type(shape).__name__)
def test_clone_shares_flyweight_style(original: Shape) -> None:
    assert original.clone().style is original.style


def test_restyling_clone_does_not_affect_original() -> None:
    styles = StyleFactory()
    original = Circle(Point(0, 0), 1, styles.get(fill="blue"))

    copy = original.clone()
    copy.style = styles.derive(copy.style, fill="orange")

    assert original.style.fill == "blue"
    assert copy.style.fill == "orange"


def test_registry_creates_independent_copies() -> None:
    registry = PrototypeRegistry()
    registry.register("marker", Circle(Point(0, 0), 2))

    first = registry.create("marker")
    second = registry.create("marker")
    first.move(10, 10)

    assert first is not second
    assert second == Circle(Point(0, 0), 2)


def test_registry_is_not_affected_by_changes_of_registered_shape() -> None:
    registry = PrototypeRegistry()
    source = Rectangle(Point(0, 0), 4, 4)
    registry.register("square", source)

    source.move(50, 50)
    source.width = 100

    assert registry.create("square") == Rectangle(Point(0, 0), 4, 4)


def test_registry_unknown_name_raises() -> None:
    registry = PrototypeRegistry()

    with pytest.raises(KeyError, match="missing"):
        registry.create("missing")


def test_registry_lists_and_removes_prototypes() -> None:
    registry = PrototypeRegistry()
    registry.register("marker", Circle(Point(0, 0), 2))
    registry.register("caption", TextLabel(Point(0, 0), "Caption"))

    registry.unregister("marker")

    assert registry.names() == ("caption",)


def test_document_duplicate_adds_shifted_copy() -> None:
    document = DrawingDocument()
    original = Rectangle(Point(0, 0), 10, 5)
    document.add(original)

    copy = document.duplicate(original, dx=0, dy=20)

    assert document.shapes() == (original, copy)
    assert copy.top_left == Point(0, 20)
    assert original.top_left == Point(0, 0)
    assert copy.style is original.style
