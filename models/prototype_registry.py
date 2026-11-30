from .shapes import Shape


class PrototypeRegistry:
    """
    Каталог пользовательских заготовок фигур.

    Хранит прототипы под именами и выдаёт их копии. Конкретные классы
    фигур реестру неизвестны — он работает только через Shape.clone().
    """

    def __init__(self) -> None:
        self._prototypes: dict[str, Shape] = {}

    def register(self, name: str, prototype: Shape) -> None:
        # Сохраняем копию, чтобы дальнейшие изменения исходной фигуры
        # не меняли заготовку.
        self._prototypes[name] = prototype.clone()

    def unregister(self, name: str) -> None:
        del self._prototypes[name]

    def create(self, name: str) -> Shape:
        try:
            prototype = self._prototypes[name]
        except KeyError:
            raise KeyError(f"Unknown prototype: {name!r}") from None
        return prototype.clone()

    def names(self) -> tuple[str, ...]:
        return tuple(self._prototypes)
