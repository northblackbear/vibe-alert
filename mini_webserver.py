# HTTP GET 요청을 받으면 간단한 문구를 돌려주는 아주 작은 웹 서버입니다.
# 파이썬 기본 라이브러리(http.server)만 사용하므로 따로 설치할 패키지가 없습니다.

from http.server import BaseHTTPRequestHandler, HTTPServer

# 서버 주소와 포트 번호
# "127.0.0.1"은 내 컴퓨터에서만 접속할 수 있다는 뜻입니다.
HOST = "127.0.0.1"
PORT = 8000

# 응답으로 돌려줄 문구
MESSAGE = "안녕하세요! 미니 웹 서버가 잘 동작하고 있어요."


class SimpleHandler(BaseHTTPRequestHandler):
    """들어온 요청을 처리하는 클래스입니다."""

    def do_GET(self):
        # GET 요청이 오면 이 함수가 실행됩니다.
        body = MESSAGE.encode("utf-8")  # 글자를 바이트로 바꿔야 보낼 수 있어요

        self.send_response(200)  # 200 = 성공
        # 한글이 깨지지 않도록 utf-8이라고 알려 줍니다.
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)  # 실제 문구를 보냅니다.


def main():
    server = HTTPServer((HOST, PORT), SimpleHandler)
    print(f"서버 시작: http://{HOST}:{PORT} (끄려면 Ctrl+C)")
    try:
        server.serve_forever()  # 요청을 계속 기다립니다.
    except KeyboardInterrupt:
        print("\n서버를 종료합니다.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
