from dataclasses import dataclass, replace


@dataclass(frozen=True, slots=True)
class Style:
    """
    Внутреннее (разделяемое) состояние фигуры — легковес.

    Объект неизменяемый, поэтому один экземпляр можно безопасно
    использовать в любом количестве фигур. Получать экземпляры следует
    через StyleFactory, чтобы одинаковые стили не дублировались.
    """

    stroke: str = "black"
    fill: str = "transparent"
    stroke_width: float = 1.0
    font_family: str = "sans-serif"


DEFAULT_STYLE = Style()


class StyleFactory:
    """
    Фабрика легковесов: для одинаковых параметров возвращает
    один и тот же экземпляр Style.
    """

    def __init__(self) -> None:
        # Стиль по умолчанию уже используется фигурами, созданными без
        # явного стиля, поэтому фабрика сразу разделяет его с ними.
        self._styles: dict[Style, Style] = {DEFAULT_STYLE: DEFAULT_STYLE}

    def get(self, **params: object) -> Style:
        return self._share(Style(**params))  # type: ignore[arg-type]

    def derive(self, base: Style, **changes: object) -> Style:
        """Возвращает общий стиль, отличающийся от base указанными полями."""
        return self._share(replace(base, **changes))

    def __len__(self) -> int:
        return len(self._styles)

    def _share(self, candidate: Style) -> Style:
        return self._styles.setdefault(candidate, candidate)
