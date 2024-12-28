import random

from .symbol import Symbol


class Reel:
    def __init__(self):
        self.symbols = (
            Symbol(uid=1, emoji='⭐️', chance=0.05),
            Symbol(uid=1, emoji='🍌', chance=0.10, multiplier_bet=2),
            Symbol(uid=1, emoji='🍇', chance=0.15, multiplier_bet=2),
            Symbol(uid=1, emoji='🍊', chance=0.20, multiplier_bet=2),
            Symbol(uid=1, emoji='🍋', chance=0.25, multiplier_bet=2),
            Symbol(uid=1, emoji='🍒', chance=0.25, multiplier_bet=2)
        )

        self.weighted_symbols = self._create_weighted_symbols()

    def _create_weighted_symbols(self) -> list['Symbol']:
        weighted_symbols = []
        for symbol in self.symbols:
            weighted_symbols.extend([symbol] * int(symbol.chance * 100))

        return weighted_symbols

    def spin(self) -> 'Symbol':
        return random.choice(self.weighted_symbols)
