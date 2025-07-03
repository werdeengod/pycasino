from dataclasses import dataclass
from enum import StrEnum
import uuid
import hashlib


class HashAlgorythmEnum(StrEnum):
    MD5 = 'md5'
    SHA256 = 'sha256'
    SHA1 = 'sha1'


@dataclass
class HashResponse:
    hash_string: str
    byte_string: bytes


class Hash:
    FORMAT_CODE: str = 'UTF-8'

    def __init__(self, data: list[str], *, algorythm: 'HashAlgorythmEnum'):
        self.data = data
        self.algorythm = algorythm

    def create(self) -> 'HashResponse':
        salt = uuid.uuid4().hex.encode(self.FORMAT_CODE)

        byte_string = ','.join(self.data).encode(self.FORMAT_CODE) + '_'.encode(self.FORMAT_CODE) + salt
        hash_string = getattr(self, f'_{self.algorythm.value}')(byte_string)

        return HashResponse(
            hash_string=hash_string,
            byte_string=byte_string
        )

    @staticmethod
    def _md5(byte_string: bytes) -> str:
        md5_hash = hashlib.md5(byte_string)
        return md5_hash.hexdigest()

    @staticmethod
    def _sha256(byte_string: bytes) -> str:
        sha265 = hashlib.sha256(byte_string)
        return sha265.hexdigest()

    @staticmethod
    def _sha1(byte_string: bytes) -> str:
        sha265 = hashlib.sha1(byte_string)
        return sha265.hexdigest()
