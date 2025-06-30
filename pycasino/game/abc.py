from typing import TYPE_CHECKING, Any, Union
from abc import ABC, abstractmethod

from pycasino.core import GameState

if TYPE_CHECKING:
    from pycasino.game.types import ResultGame


class AbstractGame(ABC):
    def __init__(self, state: 'GameState'):
        self.state = state
        self.bet = 0

    def update_bet(self, bet: int) -> None:
        self.bet = bet

    @classmethod
    @abstractmethod
    def create_game(cls, **kwargs: Any) -> 'GameState':
        pass

    @abstractmethod
    def start_game(self, bet: int) -> Union['ResultGame', list['ResultGame'], Any]:
        pass

    @abstractmethod
    def _get_result_game(self, **kwargs: Any) -> Union['ResultGame', list['ResultGame']]:
        pass
