
#req = b"GET /echo/abc HTTP/1.1\r\nHost: localhost:4221\r\nUser-Agent: curl/7.64.1\r\nAccept: */*\r\n\r\nbody"


def http_req_parser(req):
    #global req 
   
    #req = req.decode("utf-8")

    req_line_header = ""
    req_body = ""

    # look for \r\n\r\n
    # part of the string after  it is the request body
    # part of the string before it is the request line + header
    for i in range(len(req)):
        if (req[i] == "\r" and req[i+1] == "\n" and
            req[i+2] == "\r" and req[i+3] == "\n"):
            req_body = req[i+4:]
            break
        else:
            req_line_header += req[i]


    req_dict = {}
    
    request_list = req_line_header.split("\r\n")

    request_line = request_list[0]
    method, target, version = request_line.split()
    req_dict["method"] = method
    req_dict["target"] = target
    req_dict["version"] = version
   
    headers = request_list[1:]

    for i in headers:
        key, val = i.split(": ")
        req_dict[key.lower()] = val

    req_dict["body"] = req_body
    return req_dict



if __name__ == "__main__":
    http_req_parser()
