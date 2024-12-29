from typing import TYPE_CHECKING

from pycasino.abstract import SlotGame
from pycasino.hash import HashGame

from pycasino.game.classic_slot.symbols import Matrix, TypeMatrix
from pycasino.game.result_game import ResultGame, TypeResultEnum

if TYPE_CHECKING:
    from pycasino.game.classic_slot.symbols import Symbol, Reel


class ClassicSlot(SlotGame):
    def __init__(self, matrix: Matrix):
        super().__init__(matrix.fields)

        self.matrix = matrix
        self.bool_bonus = False
        self._game_hash = None

    @classmethod
    def create_game(cls, rows: int, columns: int, reel: 'Reel' = None) -> 'HashGame':
        type_matrix = TypeMatrix(rows=rows, columns=columns)
        matrix = Matrix.create_matrix(type_matrix=type_matrix, reel=reel)
        classic_slot = cls(matrix=matrix)

        hash_game = HashGame.create_hash(classic_slot)
        classic_slot._game_hash = hash_game.game_hash

        return hash_game

    def start_game(self, bet: int) -> 'ResultGame':
        HashGame.find_hash(self._game_hash).end_game()

        self.bet = bet
        self.bool_bonus = self._check_bonus_symbol()

        winning_symbols = self._calculate_pay_lines()
        if not winning_symbols:
            return ResultGame(
                type_result=TypeResultEnum.LOSE,
                winning_bet=-self.bet
            )

        winning_bet = 0
        for symbol in winning_symbols:
            if symbol.multiplier_bet:
                winning_bet += self.bet * symbol.multiplier_bet

        return ResultGame(
            type_result=TypeResultEnum.WIN,
            winning_bet=winning_bet
        )

    def _check_bonus_symbol(self) -> bool:
        counter = 0

        columns = self.matrix.type_matrix.columns
        for column in range(columns):
            for symbol in self.fields[column]:
                if symbol.bonus is True:
                    counter += 1

        if counter == columns:
            return True

        return False

    def _calculate_pay_lines(self) -> list['Symbol']:
        pay_lines = self.matrix.get_pay_lines()

        winning_symbols = []
        for line in pay_lines:
            symbols_in_line = [self.fields[col][row] for col, row in line]
            if len(set(symbols_in_line)) == 1:
                winning_symbols.append(symbols_in_line[0])

        return winning_symbols
