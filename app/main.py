import socket  # noqa: F401

class Messages:
    ok_200 = b"HTTP/1.1 200 OK\r\n\r\n"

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

    #msg_request = get_request(client_socket)
    #print(msg_request)

    bytes_sent = send_response(client_socket, Messages.ok_200)
    print(f"{bytes_sent} bytes of data sent in response")

    client_socket.close()
    server_socket.close()

if __name__ == "__main__":
    main()
