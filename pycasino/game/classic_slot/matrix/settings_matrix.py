from abc import ABC, abstractmethod
from pycasino.game.classic_slot.symbols import Reel


class SettingsMatrix(ABC):
    def __init__(self, rows: int, columns: int):
        self.rows = rows
        self.columns = columns

    def __str__(self):
        return f"{self.columns}:{self.rows}"

    @classmethod
    def from_str(cls, string: str) -> 'SettingsMatrix':
        string_split = string.split(':')
        return cls(int(string_split[1]), int(string_split[0]))

    @abstractmethod
    def payline(self) -> tuple:
        pass

    @abstractmethod
    def reel(self) -> 'Reel':
        pass
