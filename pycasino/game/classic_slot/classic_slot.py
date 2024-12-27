from pycasino.abstract import SlotGame
from pycasino.hash import HashGame


class ClassicSlot(SlotGame):
    def __init__(self, fruits_field: list):
        super().__init__(fruits_field)

    @classmethod
    def create_game(cls) -> 'HashGame':
        pass

    def start_game(self, bet: int):
        pass

    def spin(self):
        pass
