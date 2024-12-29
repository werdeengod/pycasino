from dataclasses import dataclass

from pycasino.game.classic_slot.symbols import Reel


@dataclass
class TypeMatrix:
    rows: int
    columns: int

    def __str__(self):
        return f"{self.rows}:{self.columns}"


class Matrix:
    def __init__(self, fields: list[list, ...], type_matrix: TypeMatrix):
        self.fields = fields
        self.type_matrix = type_matrix

    @classmethod
    def create_matrix(cls, type_matrix: TypeMatrix, reel: Reel | None = None) -> 'Matrix':
        reel = Reel() if not reel else reel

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

        return cls(fields, type_matrix)

    def get_pay_lines(self) -> tuple[list]:
        # pay lines format (y, x)
        pay_lines = ([])

        if str(self.type_matrix) == "5:3":
            pay_lines = (
                [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4)],
                [(1, 0), (1, 1), (1, 2), (1, 3), (1, 4)],
                [(2, 0), (2, 1), (2, 2), (2, 3), (2, 4)],
                [(0, 0), (1, 0), (2, 0)],
                [(0, 1), (1, 1), (2, 1)],
                [(0, 2), (1, 2), (2, 2)],
                [(0, 3), (1, 3), (2, 3)],
                [(0, 4), (1, 4), (2, 4)],
                [(0, 0), (1, 1), (2, 2), (1, 3), (0, 4)],
                [(0, 0), (0, 1), (1, 2), (2, 3), (2, 4)],
                [(2, 0), (2, 1), (1, 2), (0, 3), (0, 4)],
                [(0, 0), (1, 0), (1, 1), (1, 3), (1, 4), (0, 4)],
                [(2, 0), (2, 1), (1, 2), (2, 3), (2, 4)],
                [(0, 0), (0, 1), (1, 2), (0, 3), (0, 4)],
                [(0, 2), (1, 1), (2, 2), (1, 3)],
                [(0, 1), (1, 2), (2, 3), (0, 3), (2, 1)]
            )

        elif str(self.type_matrix) == "3:3":
            pay_lines = (
                [(1, 0), (1, 1), (1, 2)]
            )

        return pay_lines
