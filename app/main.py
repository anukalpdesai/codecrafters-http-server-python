import socket  # noqa: F401
import re
from app.constants import HttpResponse
from app.http_req_parser import http_req_parser

def parse_msg_request(msg_request):

    for line in msg_request.split():
        print(line)


def send_response(client_socket, message):
    return client_socket.send(message)

def get_request(client_socket):
    return client_socket.recv(1024)  

def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!")

    # TODO: Uncomment the code below to pass the first stage
    #
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    client_socket, client_addr = server_socket.accept() # wait for client

    msg_request = get_request(client_socket)

    msg_request = msg_request.decode("utf-8")

    req_dict = http_req_parser(msg_request)
    
    status_line = "HTTP/1.1 200 OK".encode("utf-8")

    response_body = req_dict["target"].removeprefix("/echo/")
    body_len = len(response_body)
    headers = "\r\nContent-Type: text/plain\r\nContent-Length: " \
    + str(body_len) + "\r\n\r\n"

    response = status_line + headers.encode("utf-8") + response_body.encode("utf-8")
    print(response)
    send_response(client_socket, response)

    
    #if (re.search(r"^GET\s+/\s", msg_request) or
    #    re.search(r"^GET\s+/index\.html\s+", msg_request)):
    #    send_response(client_socket, HttpResponse.OK.value)
    #else:
    #    send_response(client_socket, HttpResponse.NOT_FOUND.value)
    
    
    client_socket.close()
    server_socket.close()

if __name__ == "__main__":
    main()
