import socket  # noqa: F401
import re
from app.constants import HttpResponse
from app.http_req_parser import http_req_parser

def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!")

    # TODO: Uncomment the code below to pass the first stage
    #
    server_socket = socket.create_server(("localhost", 4221), reuse_port=True)
    client_socket = None
    client_addr = None
    try:
        while True:
            try:

                client_socket, client_addr = server_socket.accept() # wait for client  
                msg_request = client_socket.recv(4096)
                
                msg_request = msg_request.decode("utf-8")

                req_dict = http_req_parser(msg_request)

                #for key,value in req_dict.items():
                #     print(f"req_dict[{key}]: {value}")

                #print("***************************************")

                target = req_dict["target"]
                match(target):
                    case  "/" | "/index.html": 
                          client_socket.send(HttpResponse.OK.value)
                    case "/user-agent":
                        status_line =  "HTTP/1.1 200 OK".encode("utf-8")

                        response_body = req_dict["user-agent"]
                        body_len = len(response_body)
                        response_body = response_body.encode("utf-8")

                        headers = "\r\nContent-Type: text/plain\r\nContent-Length: " \
                        + str(body_len) + "\r\nConnection: close" + "\r\n\r\n"

                        headers = headers.encode("utf-8")

                        response = status_line + headers + response_body

                        #print(response)
                        client_socket.sendall(response)
                    case target if target.startswith("/echo"):
                        status_line = "HTTP/1.1 200 OK".encode("utf-8")

                        # sending request-target received in http-request back
                        # as http-response body
                        response_body = re.match(r"/echo/(\w*)", target)
                        if response_body is None:
                             response_body = ""
                        else:
                             response_body = response_body[1]
                        
                        body_len = len(response_body)
                        response_body = response_body.encode("utf-8")
            
                        headers = "\r\nContent-Type: text/plain\r\nContent-Length: " \
                        + str(body_len) + "\r\nConnection: close" + "\r\n\r\n"

                        headers = headers.encode("utf-8")

                        response = status_line + headers + response_body
                        #print(response)

                        client_socket.sendall(response)
                    case _:
                        client_socket.send(HttpResponse.NOT_FOUND.value)
            except Exception as e:
                    print(f"Exception occurred: {e}")
            finally:
                    if client_socket:
                        client_socket.close()
    except KeyboardInterrupt:
         print("Shutting down the server")
    finally:
        server_socket.close()

if __name__ == "__main__":
    main()
