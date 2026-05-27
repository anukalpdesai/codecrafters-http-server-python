import socket  # noqa: F401
import threading
from app.http_req_parser import http_req_parser
from app.http_req_handler import http_req_handler

def serve_client(client_socket, client_addr):
    try:
        print(f"Connected to {client_addr}")
        msg_request = client_socket.recv(4096)
        msg_request = msg_request.decode("utf-8")
        req_dict = http_req_parser(msg_request)
        print(req_dict)
        http_req_handler(req_dict, client_socket)
    except Exception as e:
                print(f"Exception occurred: {e}")
    finally:
            if client_socket:
                client_socket.close()

def main():
    print("Logs from your program will appear here!")

    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    client_socket = None
    client_addr = None
    try:
        while True:
            client_socket, client_addr = server_socket.accept() # wait for client 
            print("*******************************************************")
            print(f"In Main: Spawning thread for {client_addr}")
            t = threading.Thread(target=serve_client, args=(client_socket,client_addr,))
            t.start()
            print(f"******************************************************\n\n") 
    except KeyboardInterrupt:
         print("Shutting down the server")
    finally:
        server_socket.close()

if __name__ == "__main__":
    main()
