from typing import TYPE_CHECKING, Optional

from pycasino.game.abc import AbstractGame
from pycasino.core import Hash, StateStore, HashAlgorythmEnum
from pycasino.game.types import ResultGame, TypeResultEnum

from .matrix import SlotMatrix, SettingsMatrix

if TYPE_CHECKING:
    from .symbols import Symbol


class ClassicSlot(AbstractGame):
    def __init__(self, matrix: SlotMatrix, hash_string: str):
        super().__init__(hash_string=hash_string)

        self.matrix = matrix
        self.bool_bonus = False

    @classmethod
    def create_game(
            cls,
            settings_matrix: 'SettingsMatrix',
            *,
            hash_algorythm: Optional['HashAlgorythmEnum'] = HashAlgorythmEnum.MD5
    ) -> 'ClassicSlot':
        matrix = SlotMatrix.create_matrix(settings_matrix=settings_matrix)

        data = [str(symbol) for field in matrix.fields for symbol in field]
        hash_response = Hash(data, algorythm=hash_algorythm).create()
        StateStore.create(hash_response)

        return cls(
            matrix=matrix,
            hash_string=hash_response.hash_string
        )

    def start_game(self, bet: int) -> 'ResultGame':
        self.bet = bet
        self.bool_bonus = self._check_bonus_symbol()

        winning_symbols = self._calculate_pay_lines()
        return self._get_result_game(winning_symbols)

    def _get_result_game(self, winning_symbols: list['Symbol']):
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

        rows = self.matrix.settings_matrix.ROWS
        for row in range(rows):
            for symbol in self.matrix.fields[row]:
                if symbol.bonus is True:
                    counter += 1

        if counter == rows:
            return True

        return False

    def _calculate_pay_lines(self) -> list['Symbol']:
        pay_lines = self.matrix.settings_matrix.payline()

        winning_symbols = []
        for line in pay_lines:
            symbols_in_line = [self.matrix.fields[row][col] for row, col in line]

            # Проверяем одинаковые символы на линии
            if len(set(symbols_in_line)) == 1:
                winning_symbols.append(symbols_in_line[0])

        return winning_symbols
