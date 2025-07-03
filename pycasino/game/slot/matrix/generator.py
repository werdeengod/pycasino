from typing import TYPE_CHECKING

from pycasino.game.slot.exceptions import InfinityError

if TYPE_CHECKING:
    from pycasino.game.slot.matrix import SlotLayoutABC


class SlotGenerator:
    def __init__(self, fields: list[list, ...], layout: 'SlotLayoutABC'):
        self.fields = fields
        self.layout = layout

    @classmethod
    def create_matrix(cls, layout: 'SlotLayoutABC') -> 'SlotGenerator':
        reel = layout.reel()

        fields = []
        for y in range(layout.ROWS):
            field = []

            for x in range(layout.COLUMNS):
                symbol = reel.spin()
                if symbol.bonus is True and symbol in field:
                    attempt = 3

                    while symbol.bonus is True:
                        if attempt == 0:
                            raise InfinityError("Bonus symbol has big chance")

                        symbol = reel.spin()
                        attempt -= 1

                field.append(symbol)

            fields.append(field)

        return cls(fields, layout)

    def __str__(self) -> str:
        slots = ''

        for field in self.fields:
            for symbol in field:
                slots += str(symbol)

            slots += '\n'

        return slots




