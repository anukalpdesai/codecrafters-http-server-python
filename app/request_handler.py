import re
from app.constants import HttpResponse

def not_found_handler(req_dict, client_socket):
     client_socket.sendall(HttpResponse.NOT_FOUND.value)

def root_handler(req_dict, client_socket):
    client_socket.send(HttpResponse.OK.value)

def echo_handler(req_dict, client_socket):
    status_line = HttpResponse.OK.value

    # sending request-target received in http-request back
    # as http-response body
    response_body = re.match(r"/echo/(\w*)", req_dict["target"])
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

def user_agent_handler(req_dict, client_socket):
    status_line =  HttpResponse.OK.value

    response_body = req_dict["user-agent"]
    body_len = len(response_body)
    response_body = response_body.encode("utf-8")

    headers = "\r\nContent-Type: text/plain\r\nContent-Length: " \
    + str(body_len) + "\r\nConnection: close" + "\r\n\r\n"

    headers = headers.encode("utf-8")

    response = status_line + headers + response_body

    #print(response)
    client_socket.sendall(response)




ROUTES = {
    '/': root_handler,
    '/index.html': root_handler,
    '/user-agent': user_agent_handler
}




def request_handler(req_dict, client_socket):
    if req_dict["target"] in ROUTES:
        target = req_dict["target"]
        print(target)
        ROUTES[target](req_dict, client_socket)
    elif req_dict["target"].startswith("/echo"):
        echo_handler(req_dict, client_socket)
    else:
         not_found_handler(req_dict, client_socket)


    



