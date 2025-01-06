from typing import TYPE_CHECKING
from abc import ABC, abstractmethod

if TYPE_CHECKING:
    from pycasino.game.classic_slot.matrix import TypeMatrix


class PaylineABC(ABC):
    def __init__(self, type_matrix: 'TypeMatrix'):
        self.type_matrix = type_matrix

    @abstractmethod
    def get(self) -> tuple[list[tuple]]:
        # pay lines format (y, x)
        pass
