import socket  # noqa: F401


def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!")

    # TODO: Uncomment the code below to pass the first stage
    #
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    client_socket, client_addr = server_socket.accept() # wait for client

    message = client_socket.recv(1024)
    message = message.decode("utf-8")

    client_socket.send("http/1.1 200 okk\r\n\r\n".encode("utf-8"))



if __name__ == "__main__":
    main()
