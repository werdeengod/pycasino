from typing import TypeVar, Generic

from pycasino.hash import HashResponse
from .state import State

T = TypeVar('T')


class StateStore(Generic[T]):
    _STATES: dict[str, 'State'] = {}

    def __init__(self, hash_string: str):
        self.hash_string = hash_string

    @classmethod
    def create(cls, hash_response: 'HashResponse') -> None:
        cls._STATES[hash_response.hash_string] = State(
            byte_string=hash_response.byte_string,
            hash_string=hash_response.hash_string
        )

    @property
    def state(self) -> 'State[T]':
        return self._STATES[self.hash_string]

    def delete(self) -> None:
        del self._STATES[self.hash_string]

    def __str__(self) -> str:
        return self.hash_string
