import socket  # noqa: F401

def send_response(client_socket, message):
    return client_socket.send(message)


def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!")

    # TODO: Uncomment the code below to pass the first stage
    #
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    client_socket, client_addr = server_socket.accept() # wait for client

    bytes_sent = send_response(client_socket, 
                                   "HTTP/1.1 200 OK\r\n\r\n".encode("utf-8"))
    
    print(f"{bytes_sent} bytes of data sent in response")

    client_socket.close()
    server_socket.close()

if __name__ == "__main__":
    main()
