from typing import TYPE_CHECKING, Any, Union
from abc import ABC, abstractmethod

from pycasino.core import StateStore, HashAlgorythmEnum, State

if TYPE_CHECKING:
    from pycasino.game.types import ResultGame


class AbstractGame(ABC):
    def __init__(self, hash_string: str):
        self._hash_string = hash_string

        # Загрузка игры при инициализации в созданный state определенного хеша
        self._state = StateStore(self._hash_string).state
        self._state.load_game(self)

        self.bet = 0

    def update_bet(self, bet: int) -> None:
        self.bet = bet

    @property
    def state(self) -> 'State':
        return self._state

    @classmethod
    @abstractmethod
    def create_game(
            cls,
            hash_algorythm: 'HashAlgorythmEnum',
            **kwargs: Any
    ) -> 'AbstractGame':
        pass

    @abstractmethod
    def start_game(self, bet: int) -> Union['ResultGame', list['ResultGame'], Any]:
        pass

    @abstractmethod
    def _get_result_game(self, **kwargs: Any) -> Union['ResultGame', list['ResultGame']]:
        pass
