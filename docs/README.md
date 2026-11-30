# Структурная диаграмма итогового решения

Шаблоны: **Flyweight** (`Style`, `StyleFactory`) и **Prototype** (`Shape.clone()`, `PrototypeRegistry`).

```mermaid
classDiagram
    direction LR

    class Style {
        <<Flyweight, frozen>>
        +stroke: str
        +fill: str
        +stroke_width: float
        +font_family: str
    }

    class StyleFactory {
        <<FlyweightFactory>>
        -_styles: dict~Style, Style~
        +get(**params) Style
        +derive(base, **changes) Style
        +__len__() int
    }

    class Shape {
        <<abstract, Prototype>>
        +style: Style
        +move(dx, dy)*
        +clone()* Shape
    }

    class Circle {
        <<ConcretePrototype>>
        +center: Point
        +radius: float
        +clone() Circle
    }

    class Rectangle {
        <<ConcretePrototype>>
        +top_left: Point
        +width: float
        +height: float
        +clone() Rectangle
    }

    class TextLabel {
        <<ConcretePrototype>>
        +position: Point
        +text: str
        +clone() TextLabel
    }

    class PrototypeRegistry {
        <<Client / Registry>>
        -_prototypes: dict~str, Shape~
        +register(name, prototype)
        +unregister(name)
        +create(name) Shape
        +names() tuple
    }

    class DrawingDocument {
        <<Client>>
        -_shapes: list~Shape~
        +add(shape)
        +remove(shape)
        +move_all(dx, dy)
        +duplicate(shape, dx, dy) Shape
    }

    class Point {
        <<frozen>>
        +x: float
        +y: float
    }

    StyleFactory o--> "*" Style : кэширует
    Shape --> "1" Style : разделяемое (внутреннее) состояние
    Shape <|-- Circle
    Shape <|-- Rectangle
    Shape <|-- TextLabel
    Circle --> Point : внешнее состояние
    Rectangle --> Point
    TextLabel --> Point
    PrototypeRegistry o--> "*" Shape : хранит прототипы
    PrototypeRegistry ..> Shape : clone()
    DrawingDocument o--> "*" Shape
    DrawingDocument ..> Shape : clone()
```

## Как читать диаграмму

- **Flyweight.** Фигуры ссылаются на `Style`, но не владеют им. Один объект стиля используется всеми фигурами с одинаковым оформлением. Получать стили нужно через `StyleFactory`. Внешнее состояние (координаты, размеры, текст) хранится в самих фигурах.
- **Prototype.** `PrototypeRegistry` и `DrawingDocument` вызывают `clone()` через интерфейс `Shape` и не знают конкретных классов фигур.
- **Взаимодействие.** `clone()` копирует внешнее состояние и передаёт копии *ссылку* на тот же `Style`. Это безопасно, потому что стиль неизменяемый. Чтобы перекрасить копию, ей назначают другой легковес через `StyleFactory.derive()`.
