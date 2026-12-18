from collections.abc import Sequence
from typing import Any

from splin import operator as operator

__version__: str

class Position:
    line: int
    column: int

class Place:
    rule: str
    message: str
    position: Position

def splin(
    source: str,
    *,
    fix: bool = True,
    plugins: Sequence[Any] = (),
    rules: dict[str, Any] | None = None,
    fix_count: int = 4,
) -> tuple[str, list[Place]]: ...
def template(
    text: str, variables: dict[str, Any] | None = None, *, statement: bool = False
) -> Any: ...
