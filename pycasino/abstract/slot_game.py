from abc import ABC, abstractmethod

from .abstract_game import AbstractGame


class SlotGame(AbstractGame, ABC):
    def __init__(self, fields: list):
        super().__init__()

        self.fields = fields

    def __iter__(self) -> list:
        fields = [str(symbol) for field in self.fields for symbol in field]
        return iter(fields)

    @abstractmethod
    def spin(self):
        pass
