from typing import Optional, TypeVar, Generic, TYPE_CHECKING, Union
from pycasino.hash import Hash

if TYPE_CHECKING:
    from pycasino.game.abc import AbstractGame


class GameIsNotFinished(Exception):
    pass


T = TypeVar('T')


class State(Generic[T]):
    def __init__(
            self,
            hash_string: str,
            byte_string: bytes,
            status: bool = False,
            game: Optional[Union[T, 'AbstractGame']] = None
    ):
        self.game = game
        self._byte_string = byte_string
        self._hash_string = hash_string
        self.status = status

    @property
    def hash(self) -> str:
        return self._hash_string

    @property
    def decode_byte_string(self) -> str:
        if self.status is True:
            raise GameIsNotFinished

        return self._byte_string.decode(Hash.FORMAT_CODE)

    def load_game(self, game: Union[T, 'AbstractGame']) -> None:
        if not self.game:
            self.game = game
            self.status = True

    def end_game(self) -> bool:
        self.status = False
        return True
