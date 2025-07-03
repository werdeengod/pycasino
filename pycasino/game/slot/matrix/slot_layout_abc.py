from abc import ABC, abstractmethod
from pycasino.game.slot.symbols import Reel


class SlotLayoutABC(ABC):
    ROWS: int
    COLUMNS: int

    def __str__(self):
        return f"{self.ROWS}:{self.COLUMNS}"

    @abstractmethod
    def pay_lines(self) -> tuple[list[tuple, ...], ...]:
        pass

    @abstractmethod
    def reel(self) -> 'Reel':
        pass
