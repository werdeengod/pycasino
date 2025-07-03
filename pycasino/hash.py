from dataclasses import dataclass
from abc import ABC, abstractmethod
import uuid
import hashlib


@dataclass
class HashDTO:
    hash_string: str
    byte_string: bytes
    format_code: str


class HashGeneratorABC(ABC):
    def __init__(self, data: list[str]):
        self.data = data
        self._format_code = 'UTF-8'

    @property
    def format_code(self) -> str:
        return self._format_code

    def get_byte_string(self) -> bytes:
        salt = uuid.uuid4().hex.encode(self.format_code)
        byte_string = ','.join(self.data).encode(self.format_code) + '_'.encode(self.format_code) + salt
        return byte_string

    @abstractmethod
    def create(self) -> 'HashDTO':
        pass


class HashMD5Generator(HashGeneratorABC):
    def create(self) -> 'HashDTO':
        byte_string = self.get_byte_string()
        hash_string = hashlib.md5(byte_string).hexdigest()

        return HashDTO(
            hash_string=hash_string,
            byte_string=byte_string,
            format_code=self.format_code
        )


class HashSHA256Generator(HashGeneratorABC):
    def create(self) -> 'HashDTO':
        byte_string = self.get_byte_string()
        hash_string = hashlib.sha256(byte_string).hexdigest()

        return HashDTO(
            hash_string=hash_string,
            byte_string=byte_string,
            format_code=self.format_code
        )


class HashSHA1Generator(HashGeneratorABC):
    def create(self) -> 'HashDTO':
        byte_string = self.get_byte_string()
        hash_string = hashlib.sha1(byte_string).hexdigest()

        return HashDTO(
            hash_string=hash_string,
            byte_string=byte_string,
            format_code=self.format_code
        )
