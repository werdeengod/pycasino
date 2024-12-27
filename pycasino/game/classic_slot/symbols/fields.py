from random import randint

from .symbol import Symbol


class Fields:
    def __init__(self, fields: list):
        self.fields = fields

    @classmethod
    def _get_random_symbol(cls, symbols: tuple['Symbol']) -> Symbol:
        total_chance = sum([symbol.chance for symbol in symbols])
        random_number = randint(0, total_chance - 1)
        cumulative = 0

        for symbol in symbols:
            cumulative += symbol.chance

            if random_number <= cumulative:
                return symbol

    @classmethod
    def generate(cls, count_row: int, count_column: int) -> 'Fields':
        symbols = (
            Symbol(emoji='⭐️', chance=5),
            Symbol(emoji='🍌', chance=10),
            Symbol(emoji='🍇', chance=15),
            Symbol(emoji='🍊', chance=20),
            Symbol(emoji='🍋', chance=25),
            Symbol(emoji='🍒', chance=25)
        )

        fields = []
        for _ in range(count_column):
            field = []
            for _ in range(count_row):
                symbol = cls._get_random_symbol(symbols)
                field.append(symbol)

            fields.append(field)

        return cls(fields)
