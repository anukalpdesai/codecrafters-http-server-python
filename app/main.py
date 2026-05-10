import socket  # noqa: F401
import re

class Messages:
    ok_200 = b"HTTP/1.1 200 OK\r\n\r\n"
    not_found_404 = b"HTTP/1.1 404 Not Found\r\n\r\n"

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

    if (re.search(r"^GET\s+/\s", msg_request) or
        re.search(r"^GET\s+/index.html", msg_request)):
        send_response(client_socket, Messages.ok_200)
    else:
        send_response(client_socket, Messages.not_found_404)



    client_socket.close()
    server_socket.close()

if __name__ == "__main__":
    main()
