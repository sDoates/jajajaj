import socket
import datetime
import json

def handle_request(request_data):
    lines = request_data.split('\r\n')
    if not lines:
        return "HTTP/1.1 400 Bad Request\r\n\r\n"

    first_line = lines[0]
    parts = first_line.split(' ')
    if len(parts) < 2:
        return "HTTP/1.1 400 Bad Request\r\n\r\n"

    method, path = parts[0], parts[1]

    if path == '/':
        response_body = "<h1>Здравствуйте, как дела?</h1>"
        return f"HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n{response_body}"
    elif path == '/about':
        response_body = "<h1>О странице</h1>"
        return f"HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n{response_body}"
    elif path == '/api/info':
        data = {"student": "Ivan", "grade": 5}
        json_response = json.dumps(data, ensure_ascii=False)
        return f"HTTP/1.1 200 OK\r\nContent-Type: application/json; charset=utf-8\r\n\r\n{json_response}"
    else:
        response_body = "<h1>404 Ошибочка</h1>"
        return f"HTTP/1.1 404 Not Found\r\nContent-Type: text/html; charset=utf-8\r\n\r\n{response_body}"

def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', 8080))
    server_socket.listen(5)
    print("Server is running on http://localhost:8080")

    try:
        while True:
            client_socket, addr = server_socket.accept()
            print(f"Connection from {addr}")

            request_data = client_socket.recv(4096).decode('utf-8')
            if not request_data:
                client_socket.close()
                continue

            response = handle_request(request_data)
            client_socket.sendall(response.encode('utf-8'))
            client_socket.close()

    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server_socket.close()

if __name__ == "__main__":
    main()