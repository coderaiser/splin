from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Position:
    line: int
    column: int


@dataclass(frozen=True, slots=True)
class Place:
    rule: str
    message: str
    position: Position
