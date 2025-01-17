from typing import TYPE_CHECKING
import random

from pycasino.game.classic_slot.exceptions import ReelError

if TYPE_CHECKING:
    from .symbol import Symbol


class Reel:
    def __init__(self, symbols: tuple['Symbol']):
        self.symbols = symbols

        if sum([symbol.chance for symbol in self.symbols]) != 1:
            raise ReelError("Chances in symbols > 1!")

        self.weighted_symbols = self._create_weighted_symbols()

    def _create_weighted_symbols(self) -> list['Symbol']:
        weighted_symbols = []
        for symbol in self.symbols:
            weighted_symbols.extend([symbol] * int(symbol.chance * 100))

        return weighted_symbols

    def spin(self) -> 'Symbol':
        return random.choice(self.weighted_symbols)
