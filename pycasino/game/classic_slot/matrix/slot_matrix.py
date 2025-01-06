from typing import TYPE_CHECKING, Type

from pycasino.game.classic_slot.symbols import Reel
from pycasino.game.classic_slot.lines import PaylineABC, DefaultPayline

if TYPE_CHECKING:
    from pycasino.game.classic_slot.matrix import TypeMatrix


class SlotMatrix:
    def __init__(self, fields: list[list, ...], type_matrix: 'TypeMatrix', payline: 'PaylineABC'):
        self.fields = fields
        self.type_matrix = type_matrix
        self._payline = payline

    @classmethod
    def create_matrix(
            cls,
            type_matrix: 'TypeMatrix',
            reel: Reel | None,
            payline: Type['PaylineABC'] | None
    ) -> 'SlotMatrix':

        reel = Reel() if not reel else reel
        payline = DefaultPayline(type_matrix) if not payline else payline(type_matrix)

        fields = []
        for y in range(type_matrix.columns):
            field = []

            for x in range(type_matrix.rows):
                symbol = reel.spin()
                if symbol.bonus is True and symbol in field:
                    while symbol.bonus is True:
                        symbol = reel.spin()

                field.append(symbol)

            fields.append(field)

        return cls(fields, type_matrix, payline)

    def get_pay_lines(self) -> tuple[list]:
        pay_lines = self._payline.get()
        return pay_lines
