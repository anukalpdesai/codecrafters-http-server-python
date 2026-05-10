from enum import Enum

class httpReponses(Enum):
    OK = b"HTTP/1.1 200 OK\r\n\r\n"
    NOT_FOUND = b"HTTP/1.1 404 Not Found\r\n\r\n"
