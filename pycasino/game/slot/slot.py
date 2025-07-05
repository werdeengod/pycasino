from typing import TYPE_CHECKING, Optional, Type
from itertools import chain

from pycasino.hash import HashGeneratorABC, HashMD5Generator
from pycasino.state import StateStore
from pycasino.game.abc import AbstractGame
from pycasino.game.types import ResultGame, TypeResultEnum

from .matrix import SlotGenerator, SlotLayoutABC

if TYPE_CHECKING:
    from .symbols import Symbol


class Slot(AbstractGame):
    def __init__(self, matrix: 'SlotGenerator', hash_string: str):
        super().__init__(hash_string=hash_string)
        self.matrix = matrix

    @classmethod
    def create_game(
            cls,
            layout: 'SlotLayoutABC',
            hash_generator: Optional[Type['HashGeneratorABC']] = None
    ) -> 'Slot':
        if not hash_generator:
            hash_generator = HashMD5Generator

        matrix = SlotGenerator.create_matrix(layout=layout)
        data = [str(symbol) for field in matrix.fields for symbol in field]

        hash_response = hash_generator(data).create()
        StateStore.create(hash_response)

        return cls(
            matrix=matrix,
            hash_string=hash_response.hash_string
        )

    def start_game(self, bet: int) -> list['ResultGame', bool]:
        self.bet = bet

        winning_symbols = self._calculate_pay_lines()
        result_game = self._get_result_game(winning_symbols)

        return [result_game, self._check_bonus_symbol()]

    def _get_result_game(self, winning_symbols: list['Symbol']) -> 'ResultGame':
        # Делаем сгенерированный хеш неактивным, чтобы игру можно было проверить после завершения
        self.state.end_game()

        def calculate_winning_bet():
            winning_bet = 0
            for symbol in winning_symbols:
                if symbol.multiplier_bet:
                    winning_bet += self.bet * symbol.multiplier_bet

            return winning_bet

        if not winning_symbols:
            return ResultGame(
                type_result=TypeResultEnum.LOSE,
                winning_bet=-self.bet
            )

        return ResultGame(
            type_result=TypeResultEnum.WIN,
            winning_bet=calculate_winning_bet()
        )

    def _check_bonus_symbol(self) -> bool:
        # Подсчет символов бонуса, если такие есть
        counter = 0

        columns = self.matrix.layout.COLUMNS
        for column in range(columns):
            for symbol in self.matrix.fields[column]:
                if symbol.bonus is True:
                    counter += 1

        if counter == columns:
            return True

        return False

    def _calculate_pay_lines(self) -> list['Symbol']:
        pay_lines = self.matrix.layout.pay_lines()

        winning_symbols = []
        for line in pay_lines:
            symbols_in_line = [self.matrix.fields[row][col] for row, col in line]

            # Проверяем одинаковые символы на линии
            if len(set(symbols_in_line)) == 1:
                winning_symbols.append(symbols_in_line[0])

        return winning_symbols
