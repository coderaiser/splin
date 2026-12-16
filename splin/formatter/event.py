from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class FileEvent:
    name: str
    source: str
    places: list
    index: int
    count: int
    files_count: int
    errors_count: int
