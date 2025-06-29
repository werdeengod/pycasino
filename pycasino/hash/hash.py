from typing import TypeVar, Generic
import uuid
import hashlib

from .storage import Storage


T = TypeVar('T')


class Hash(Generic[T]):
    _HASHES: dict[str, 'Storage'] = {}
    FORMAT_CODE: str = 'UTF-8'

    def __init__(self, game_hash: str):
        self.game_hash = game_hash

    @classmethod
    def create_hash(cls, data: list[str]) -> 'Hash':
        salt = uuid.uuid4().hex.encode(cls.FORMAT_CODE)
        byte_string = ','.join(data).encode(cls.FORMAT_CODE) + '_'.encode(cls.FORMAT_CODE) + salt

        md5_hash = hashlib.md5(byte_string)
        get_hash = md5_hash.hexdigest()
        hash_game = cls(get_hash)

        cls._HASHES[get_hash] = Storage(
            byte_string=byte_string,
            hash_game=hash_game
        )

        return hash_game

    @classmethod
    def find_hash(cls, game_hash: str) -> 'Hash':
        hash_game = cls._HASHES.get(game_hash)
        if not hash_game:
            return

        return cls(game_hash)

    @property
    def storage(self) -> 'Storage[T]':
        storage = self._HASHES[self.game_hash]
        return storage

    def delete_hash(self) -> None:
        if self._HASHES.get(self.game_hash):
            del self._HASHES[self.game_hash]

    def __str__(self) -> str:
        return self.game_hash
