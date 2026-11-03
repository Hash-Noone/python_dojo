"""
Solution for Drill 09: Custom Hashable Object
"""

class Point:
    def __init__(self, x: int, y: int):
        if not isinstance(x, int) or isinstance(x, bool):
            raise TypeError("x must be an integer")
        if not isinstance(y, int) or isinstance(y, bool):
            raise TypeError("y must be an integer")
        super().__setattr__("_x", x)
        super().__setattr__("_y", y)

    @property
    def x(self) -> int:
        return self._x

    @property
    def y(self) -> int:
        return self._y

    def __setattr__(self, name, value):
        raise AttributeError("Point instances are immutable")

    def __eq__(self, other) -> bool:
        if not isinstance(other, Point):
            return False
        return self._x == other._x and self._y == other._y

    def __hash__(self) -> int:
        return hash((self._x, self._y))
