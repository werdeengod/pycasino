from typing import TYPE_CHECKING

from pycasino.game.abc import AbstractGame
from pycasino.hash import HashGame

from pycasino.game.classic_slot.matrix import SlotMatrix, SettingsMatrix
from pycasino.game.result_game import ResultGame, TypeResultEnum

if TYPE_CHECKING:
    from pycasino.game.classic_slot.symbols import Symbol


class ClassicSlot(AbstractGame):
    def __init__(self, matrix: SlotMatrix, game_hash: str):
        super().__init__()

        self.matrix = matrix
        self._game_hash = game_hash

        self.bool_bonus = False

    @classmethod
    def create_game(cls, settings_matrix: 'SettingsMatrix') -> 'HashGame':
        matrix = SlotMatrix.create_matrix(settings_matrix=settings_matrix)
        list_game = [str(symbol) for field in matrix.fields for symbol in field]
        hash_game = HashGame.create_hash(list_game)

        classic_slot = cls(
            matrix=matrix,
            game_hash=hash_game.game_hash
        )

        hash_game.load_game(game=classic_slot)
        return hash_game

    def start_game(self, bet: int) -> 'ResultGame':
        self.bet = bet
        self.bool_bonus = self._check_bonus_symbol()

        winning_symbols = self._calculate_pay_lines()
        return self._get_result_game(winning_symbols)

    def _get_result_game(self, winning_symbols: list['Symbol']):
        # Делаем сгенерированный хеш неактивным, чтобы игру можно было проверить после завершения
        HashGame.find_hash(self._game_hash).end_game()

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
