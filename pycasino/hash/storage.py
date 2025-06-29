from typing import Optional, TypeVar, Generic, TYPE_CHECKING

if TYPE_CHECKING:
    from .hash import Hash


T = TypeVar('T')


class Storage(Generic[T]):
    def __init__(self, hash_game: 'Hash', byte_string: bytes, game_status: bool = False, game: Optional[T] = None):
        self._hash_game = hash_game

        self.game = game
        self._byte_string = byte_string
        self.game_status = game_status

    @property
    def decode_byte_string(self) -> str:
        if self.game_status is True:
            raise

        format_code = self._hash_game.FORMAT_CODE
        return self._byte_string.decode(format_code)

    @property
    def hash(self) -> 'Hash':
        return self._hash_game

    def load_game(self, game: T) -> None:
        if not self.game:
            self.game = game
            self.game_status = True

    def end_game(self) -> None:
        self.game_status = False
