from typing import TYPE_CHECKING

import uuid
import hashlib

if TYPE_CHECKING:
    from pycasino.abstract import AbstractGame


class HashGame:
    HASHES: dict = {}

    def __init__(self, game_hash: str):
        self.game_hash = game_hash

    @classmethod
    def create_hash(cls, game: 'AbstractGame') -> 'HashGame':
        salt = uuid.uuid4().hex.encode('UTF-8')
        byte_string = ','.join(list(game)).encode('UTF-8') + '_'.encode('UTF-8') + salt
        _hash = hashlib.md5(byte_string)

        get_hash = _hash.hexdigest()
        cls.HASHES[get_hash] = [game, byte_string.decode('UTF-8'), True]

        return cls(get_hash)

    @property
    def game(self) -> 'AbstractGame':
        return self.HASHES.get(self.game_hash)[0]

    @property
    def game_byte_string(self) -> str:
        return self.HASHES.get(self.game_hash)[1]

    @property
    def game_status(self) -> bool:
        return self.HASHES.get(self.game_hash)[2]

    @game_status.setter
    def game_status(self, new_bool: bool):
        self.HASHES.get(self.game_hash)[2] = new_bool
