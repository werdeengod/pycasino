from typing import TYPE_CHECKING
from dataclasses import dataclass

import uuid
import hashlib

if TYPE_CHECKING:
    from pycasino.game.abc import AbstractGame


@dataclass
class Storage:
    byte_string: bytes
    game_status: bool = False
    game: 'AbstractGame' = None


class HashGame:
    _HASHES: dict[str, 'Storage'] = {}
    _CODE: str = 'UTF-8'

    def __init__(self, game_hash: str):
        self.game_hash = game_hash

    @classmethod
    def create_hash(cls, list_game: list) -> 'HashGame':
        salt = uuid.uuid4().hex.encode(cls._CODE)
        byte_string = ','.join(list_game).encode(cls._CODE) + '_'.encode(cls._CODE) + salt

        md5_hash = hashlib.md5(byte_string)
        get_hash = md5_hash.hexdigest()

        cls._HASHES[get_hash] = Storage(byte_string=byte_string)
        return cls(get_hash)

    @classmethod
    def find_hash(cls, game_hash: str) -> 'HashGame':
        hash_game = cls._HASHES.get(game_hash)
        if not hash_game:
            return

        return cls(game_hash)

    @property
    def storage(self) -> 'Storage':
        storage = self._HASHES[self.game_hash]
        return storage

    def load_game(self, game: 'AbstractGame') -> None:
        if not self.storage.game:
            self.storage.game = game
            self.storage.game_status = True

    def delete_hash(self) -> None:
        if self._HASHES.get(self.game_hash):
            del self._HASHES[self.game_hash]

    def end_game(self) -> None:
        self.storage.game_status = False
