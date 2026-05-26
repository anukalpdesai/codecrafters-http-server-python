from enum import Enum

class HttpResponse(Enum):
    # Use when you need to send only a 200 acknowledgement
    OK_ONLY = b"HTTP/1.1 200 OK\r\n\r\n"
    NOT_FOUND_ONLY = b"HTTP/1.1 404 Not Found\r\n\r\n"
    # Use when you need to send the respose line with header and body
    OK = b"HTTP/1.1 200 OK\r\n"


