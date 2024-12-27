from pycasino.abstract import SlotGame
from pycasino.hash import HashGame

from pycasino.game.classic_slot.symbols import Fields, Symbol


class ClassicSlot(SlotGame):
    def __init__(self, fields: list[list['Symbol'], ...]):
        super().__init__(fields)

    @classmethod
    def create_game(cls) -> 'HashGame':
        fields = Fields.generate(count_row=5, count_column=4)
        classic_slot = cls(fields.fields)

        hash_game = HashGame.create_hash(classic_slot)
        return hash_game

    def start_game(self, bet: int):
        self.bet = bet

    def spin(self):
        pass
