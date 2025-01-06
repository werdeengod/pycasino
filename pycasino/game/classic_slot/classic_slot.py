from typing import TYPE_CHECKING, Type

from pycasino.game.abc import AbstractGame
from pycasino.hash import HashGame

from pycasino.game.classic_slot.matrix import SlotMatrix, TypeMatrix
from pycasino.game.result_game import ResultGame, TypeResultEnum

if TYPE_CHECKING:
    from pycasino.game.classic_slot.lines import PaylineABC
    from pycasino.game.classic_slot.symbols import Symbol, Reel


class ClassicSlot(AbstractGame):
    def __init__(self, matrix: SlotMatrix, game_hash: str):
        super().__init__()

        self.matrix = matrix
        self._game_hash = game_hash

        self.bool_bonus = False

    @classmethod
    def create_game(
            cls,
            rows: int,
            columns: int,
            reel: 'Reel' = None,
            payline: Type['PaylineABC'] = None
    ) -> 'HashGame':

        type_matrix = TypeMatrix(rows=rows, columns=columns)
        matrix = SlotMatrix.create_matrix(type_matrix=type_matrix, reel=reel, payline=payline)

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

        columns = self.matrix.type_matrix.columns
        for column in range(columns):
            for symbol in self.matrix.fields[column]:
                if symbol.bonus is True:
                    counter += 1

        if counter == columns:
            return True

        return False

    def _calculate_pay_lines(self) -> list['Symbol']:
        pay_lines = self.matrix.get_pay_lines()

        winning_symbols = []
        for line in pay_lines:
            symbols_in_line = [self.matrix.fields[col][row] for col, row in line]

            # Проверяем одинаковые символы на линии
            if len(set(symbols_in_line)) == 1:
                winning_symbols.append(symbols_in_line[0])

        return winning_symbols
