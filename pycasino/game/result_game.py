from enum import IntEnum
from dataclasses import dataclass


class TypeResult(IntEnum):
    WIN = 1
    LOSE = 2
    DRAW = 3


@dataclass
class ResultGame:
    type_result: TypeResult
    change_balance: int
