import random

from .symbol import Symbol


class Reel:
    def __init__(self):
        self.symbols = (
            Symbol(uid=1, emoji='⭐️', chance=0.05),
            Symbol(uid=2, emoji='🍌', chance=0.10, multiplier_bet=2.5),
            Symbol(uid=3, emoji='🍇', chance=0.15, multiplier_bet=1.5),
            Symbol(uid=4, emoji='🍊', chance=0.20, multiplier_bet=1),
            Symbol(uid=5, emoji='🍋', chance=0.25, multiplier_bet=0.5),
            Symbol(uid=6, emoji='🍒', chance=0.25, multiplier_bet=0.5)
        )

        self.weighted_symbols = self._create_weighted_symbols()

    def _create_weighted_symbols(self) -> list['Symbol']:
        weighted_symbols = []
        for symbol in self.symbols:
            weighted_symbols.extend([symbol] * int(symbol.chance * 100))

        return weighted_symbols

    def spin(self) -> 'Symbol':
        return random.choice(self.weighted_symbols)
