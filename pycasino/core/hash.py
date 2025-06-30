from typing import TypeVar, Generic
import uuid
import hashlib

from .game_state import GameState


T = TypeVar('T')


class Hash(Generic[T]):
    _HASHES: dict[str, 'GameState'] = {}
    FORMAT_CODE: str = 'UTF-8'

    def __init__(self, hash_game: str):
        self.hash_game = hash_game

    @classmethod
    def create_hash(cls, data: list[str]) -> 'Hash':
        salt = uuid.uuid4().hex.encode(cls.FORMAT_CODE)
        byte_string = ','.join(data).encode(cls.FORMAT_CODE) + '_'.encode(cls.FORMAT_CODE) + salt

        md5_hash = hashlib.md5(byte_string)
        get_hash = md5_hash.hexdigest()
        hash_game = cls(get_hash)

        cls._HASHES[get_hash] = GameState(
            byte_string=byte_string
        )

        return hash_game

    @classmethod
    def find_hash(cls, hash_game: str) -> 'Hash':
        hash_game = cls._HASHES.get(hash_game)
        if not hash_game:
            return

        return cls(hash_game)

    @property
    def state(self) -> 'GameState[T]':
        state = self._HASHES[self.hash_game]
        return state

    def delete_hash(self) -> None:
        if self._HASHES.get(self.hash_game):
            del self._HASHES[self.hash_game]

    def __str__(self) -> str:
        return self.hash_game
