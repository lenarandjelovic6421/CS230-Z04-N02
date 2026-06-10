import socket
import time

HOST = "127.0.0.1"
PORT = 8100

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"Server radi na portu {PORT} i čeka zahtev...")

while True:
    conn, addr = server.accept()

    with conn:
        ime_fajla = conn.recv(1024).decode("utf-8")
        print(f"Server je primio zahtev za fajl: {ime_fajla}")

        time.sleep(2)

        odgovor = f"Server je proverio zahtev za fajl: {ime_fajla}"
        conn.sendall(odgovor.encode("utf-8"))