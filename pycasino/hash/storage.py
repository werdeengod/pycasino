from typing import Optional, TypeVar, Generic


T = TypeVar('T')


class Storage(Generic[T]):
    def __init__(self, byte_string: bytes, game_status: bool = False, game: Optional[T] = None):
        self.game = game
        self.byte_string = byte_string
        self.game_status = game_status

    def load_game(self, game: T) -> None:
        if not self.game:
            self.game = game
            self.game_status = True

    def end_game(self) -> None:
        self.game_status = False
