# 소켓(socket)으로 http://localhost:8000 에 GET 요청을 보내고,
# 서버의 응답(상태 줄, 헤더, 본문)을 받은 그대로 출력하는 아주 작은 웹 클라이언트입니다.

import socket
import sys


def main():
    # HTTP에서는 줄바꿈을 "\r\n"으로 하고, 빈 줄로 요청이 끝났음을 알립니다.
    # HTTP/1.0은 서버가 응답을 다 보내면 연결을 닫아 줍니다.
    request = b"GET / HTTP/1.0\r\nHost: localhost:8000\r\n\r\n"

    try:
        # 서버에 연결해서 요청을 보냅니다. (10초 동안 응답이 없으면 포기)
        with socket.create_connection(("localhost", 8000), timeout=10) as sock:
            sock.sendall(request)

            # 서버가 연결을 닫을 때까지 조금씩 받아서 모읍니다.
            response = b""
            while data := sock.recv(4096):
                response += data
    except OSError as e:
        print(f"요청에 실패했어요. 서버가 켜져 있는지 확인하세요: {e}")
        sys.exit(1)

    # 받은 바이트를 바꾸지 않고 그대로 출력합니다.
    sys.stdout.buffer.write(response)


if __name__ == "__main__":
    main()
