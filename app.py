from document import DrawingDocument
from legacy import export_to_dict, render_text
from models import Circle, Point, PrototypeRegistry, Rectangle, StyleFactory, TextLabel


def build_demo_document(styles: StyleFactory) -> DrawingDocument:
    document = DrawingDocument()

    # Flyweight: одинаковые параметры — один и тот же объект стиля.
    style_1 = styles.get(stroke="navy", fill="lightblue", stroke_width=2)
    style_2 = styles.get(stroke="navy", fill="lightblue", stroke_width=2)

    document.add(Circle(Point(10, 10), 5, style_1))
    document.add(Rectangle(Point(20, 15), 30, 10, style_2))
    document.add(TextLabel(Point(5, 40), "Design Patterns", styles.get(font_family="serif")))

    return document


def build_registry(styles: StyleFactory) -> PrototypeRegistry:
    registry = PrototypeRegistry()
    registry.register("marker", Circle(Point(0, 0), 2, styles.get(stroke="red", fill="red")))
    registry.register("caption", TextLabel(Point(0, 0), "Caption", styles.get(font_family="serif")))
    return registry


def main() -> None:
    styles = StyleFactory()
    document = build_demo_document(styles)
    registry = build_registry(styles)

    # Prototype: дублирование фигуры без знания её конкретного класса.
    rectangle = document.shapes()[1]
    copy = document.duplicate(rectangle, dx=0, dy=20)
    copy.style = styles.derive(copy.style, fill="orange")

    # Prototype: создание фигур из пользовательских заготовок.
    for x in range(0, 50, 10):
        marker = registry.create("marker")
        marker.move(x, 60)
        document.add(marker)

    print("TEXT RENDER")
    print(render_text(document.shapes()))
    print()
    print("DICT EXPORT")
    print(export_to_dict(document.shapes()))
    print()
    print("FLYWEIGHT")
    unique = {id(shape.style) for shape in document.shapes()}
    print(f"shapes: {len(document.shapes())}, distinct style objects: {len(unique)}")
    print(f"styles in factory: {len(styles)}")
    print(f"original rectangle fill after restyling the copy: {rectangle.style.fill}")
    print()
    print("PROTOTYPE")
    print(f"registered prototypes: {', '.join(registry.names())}")


if __name__ == "__main__":
    main()
