from abc import ABC, abstractmethod

from .abstract_game import AbstractGame


class SlotGame(AbstractGame, ABC):
    def __init__(self, fruits_field: list):
        super().__init__()

        self.fruits_field = fruits_field

    def __iter__(self) -> list:
        return iter(self.fruits_field)

    @abstractmethod
    def spin(self):
        pass
