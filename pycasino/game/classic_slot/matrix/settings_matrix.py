from abc import ABC, abstractmethod
from pycasino.game.classic_slot.symbols import Reel


class SettingsMatrix(ABC):
    ROWS: int
    COLUMNS: int

    def __str__(self):
        return f"{self.ROWS}:{self.COLUMNS}"

    @abstractmethod
    def payline(self) -> tuple:
        pass

    @abstractmethod
    def reel(self) -> 'Reel':
        pass
