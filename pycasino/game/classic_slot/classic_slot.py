from typing import TYPE_CHECKING

from pycasino.abstract import SlotGame
from pycasino.hash import HashGame

from pycasino.game.classic_slot.symbols import Matrix, TypeMatrix
from pycasino.game.result_game import ResultGame, TypeResult

if TYPE_CHECKING:
    from pycasino.game.classic_slot.symbols.symbol import Symbol


class ClassicSlot(SlotGame):
    def __init__(self, matrix: Matrix):
        super().__init__(matrix.fields)

        self.matrix = matrix

    @classmethod
    def create_game(cls, rows: int, columns: int) -> 'HashGame':
        type_matrix = TypeMatrix(rows=rows, columns=columns)
        matrix = Matrix.create_matrix(type_matrix=type_matrix)
        classic_slot = cls(matrix)

        hash_game = HashGame.create_hash(classic_slot)
        return hash_game

    def start_game(self, bet: int) -> 'ResultGame':
        self.bet = bet

        bool_bonus = self._check_bonus_symbol()
        if bool_bonus:
            pass

        winning_symbols = self._calculate_pay_lines()
        if not winning_symbols:
            return ResultGame(
                type_result=TypeResult.LOSE,
                change_balance=-self.bet
            )

        winning_bet = 0
        for symbol in winning_symbols:
            winning_bet += self.bet * symbol.multiplier_bet

        return ResultGame(
            type_result=TypeResult.WIN,
            change_balance=winning_bet
        )

    def _check_bonus_symbol(self) -> bool:
        counter = 0

        columns = self.matrix.type_matrix.columns
        for column in range(columns):
            for symbol in self.fields[column]:
                if symbol.uid == 1:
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


