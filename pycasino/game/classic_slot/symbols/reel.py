import random

from pycasino.game.classic_slot.exceptions import ReelError

from .symbol import Symbol


class Reel:
    def __init__(self, symbols: tuple[Symbol] | None = None):
        if symbols:
            if sum([symbol.chance for symbol in symbols]) != 1:
                raise ReelError("Chances in symbols > 1!")
            self.symbols = symbols

        else:
            self.symbols = (
                Symbol(id=1, emoji='⭐️', chance=0.05, bonus=True),
                Symbol(id=2, emoji='🍌', chance=0.10, multiplier_bet=2.5),
                Symbol(id=3, emoji='🍇', chance=0.15, multiplier_bet=1.5),
                Symbol(id=4, emoji='🍊', chance=0.20, multiplier_bet=1),
                Symbol(id=5, emoji='🍋', chance=0.25, multiplier_bet=0.5),
                Symbol(id=6, emoji='🍒', chance=0.25, multiplier_bet=0.5)
            )

        self.weighted_symbols = self._create_weighted_symbols()

    def _create_weighted_symbols(self) -> list['Symbol']:
        weighted_symbols = []
        for symbol in self.symbols:
            weighted_symbols.extend([symbol] * int(symbol.chance * 100))

        return weighted_symbols

    def spin(self) -> 'Symbol':
        return random.choice(self.weighted_symbols)
