from typing import TYPE_CHECKING
from dataclasses import dataclass

import uuid
import hashlib

if TYPE_CHECKING:
    from pycasino.abstract import AbstractGame


@dataclass
class Storage:
    game: 'AbstractGame'
    byte_string: bytes
    game_status: bool


class HashGame:
    _HASHES: dict[str, 'Storage'] = {}
    _CODE: str = 'UTF-8'

    def __init__(self, game_hash: str):
        self.game_hash = game_hash

    @classmethod
    def create_hash(cls, game: 'AbstractGame') -> 'HashGame':
        salt = uuid.uuid4().hex.encode(cls._CODE)
        byte_string = ','.join(list(game)).encode(cls._CODE) + '_'.encode(cls._CODE) + salt

        md5_hash = hashlib.md5(byte_string)
        get_hash = md5_hash.hexdigest()

        cls._HASHES[get_hash] = Storage(
            game=game,
            byte_string=byte_string,
            game_status=True
        )

        return cls(get_hash)

    @property
    def game(self) -> 'AbstractGame':
        return self._HASHES.get(self.game_hash).game

    @property
    def game_byte_string(self) -> str:
        return self._HASHES.get(self.game_hash).byte_string

    @property
    def game_status(self) -> bool:
        return self._HASHES.get(self.game_hash).game_status

    def end_game(self):
        self._HASHES.get(self.game_hash).game_status = False
