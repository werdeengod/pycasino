from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pycasino.game.classic_slot.matrix import SettingsMatrix


class SlotMatrix:
    def __init__(self, fields: list[list, ...], settings_matrix: 'SettingsMatrix'):
        self.fields = fields
        self.settings_matrix = settings_matrix

    @classmethod
    def create_matrix(cls, settings_matrix: 'SettingsMatrix') -> 'SlotMatrix':
        reel = settings_matrix.reel()

        fields = []
        for y in range(settings_matrix.ROWS):
            field = []

            for x in range(settings_matrix.COLUMNS):
                symbol = reel.spin()
                if symbol.bonus is True and symbol in field:
                    while symbol.bonus is True:
                        symbol = reel.spin()

                field.append(symbol)

            fields.append(field)

        return cls(fields, settings_matrix)

    def __str__(self) -> str:
        slots = ''

        for field in self.fields:
            for symbol in field:
                slots += str(symbol)

            slots += '\n'

        return slots




