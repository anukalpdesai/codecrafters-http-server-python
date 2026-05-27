import re
from app.constants import HttpResponse

def not_found_handler(req_dict, client_socket):
    print(HttpResponse.NOT_FOUND_ONLY.value)
    client_socket.sendall(HttpResponse.NOT_FOUND_ONLY.value)

def root_handler(req_dict, client_socket):
    print(HttpResponse.OK_ONLY.value)
    client_socket.sendall(HttpResponse.OK_ONLY.value)

def echo_handler(req_dict, client_socket):
    status_line = HttpResponse.OK.value

    # sending request-target received in http-request back
    # as http-response body
    response_body = req_dict["target"].removeprefix("/echo/")       
    body_len = len(response_body)
    response_body = response_body.encode("utf-8")

    headers = (
        f"Content-Type: text/plain\r\n",
        f"Content-Length: {str(body_len)}\r\n",
        f"Connection: close\r\n\r\n",
    )

    headers = "".join(headers).encode("utf-8")
    response = status_line + headers + response_body
    print(response)
    client_socket.sendall(response)

def user_agent_handler(req_dict, client_socket):
    status_line = b"HTTP/1.1 200 OK\r\n"

    response_body = req_dict["user-agent"]
    body_len = len(response_body)
    response_body = response_body.encode("utf-8")

    headers = (
        f"Content-Type: text/plain\r\n",
        f"Content-Length: {str(body_len)}\r\n",
        f"Connection: close\r\n\r\n",
    )

    headers = "".join(headers).encode("utf-8")
    response = status_line + headers + response_body
    print(response)
    client_socket.sendall(response)

ROUTES = {
    '/': root_handler,
    '/index.html': root_handler,
    '/user-agent': user_agent_handler
}

def http_req_handler(req_dict, client_socket):
    if req_dict["target"] in ROUTES:
        target = req_dict["target"]
        print(target)
        ROUTES[target](req_dict, client_socket)
    elif req_dict["target"].startswith("/echo/"):
        echo_handler(req_dict, client_socket)
    else:
         not_found_handler(req_dict, client_socket)


    



