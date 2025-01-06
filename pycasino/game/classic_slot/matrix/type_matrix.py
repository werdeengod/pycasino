from dataclasses import dataclass


@dataclass
class TypeMatrix:
    rows: int
    columns: int

    def __str__(self):
        return f"{self.rows}:{self.columns}"