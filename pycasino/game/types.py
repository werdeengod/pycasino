from enum import IntEnum
from dataclasses import dataclass


class NvutiTypeNumberEnum(IntEnum):
    LOW = 1
    HIGH = 2


class TypeResultEnum(IntEnum):
    WIN = 1
    LOSE = 2
    DRAW = 3


@dataclass
class ResultGame:
    type_result: TypeResultEnum
    winning_bet: int
