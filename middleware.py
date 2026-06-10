import socket
import time
from pathlib import Path

MIDDLEWARE_HOST = "127.0.0.1"
MIDDLEWARE_PORT = 8000

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 8100

BASE_DIR = Path(__file__).parent
FILES_DIR = BASE_DIR / "fajlovi"

FILES_DIR.mkdir(exist_ok=True)
test_fajl = FILES_DIR / "data.txt"

if not test_fajl.exists():
    test_fajl.write_text("Ovo je test fajl.", encoding="utf-8")


middleware = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
middleware.bind((MIDDLEWARE_HOST, MIDDLEWARE_PORT))
middleware.listen()

print(f"Middleware radi na portu {MIDDLEWARE_PORT} i čeka klijenta...")

while True:
    conn, addr = middleware.accept()

    with conn:
        ime_fajla = conn.recv(1024).decode("utf-8")
        print(f"\nMiddleware je primio zahtev za fajl: {ime_fajla}")

        print("Middleware proverava fajl sistem...")
        time.sleep(2)

        putanja_fajla = FILES_DIR / ime_fajla

        if putanja_fajla.exists():
            rezultat_fajl_sistema = f"Fajl '{ime_fajla}' postoji u fajl sistemu middleware-a."
        else:
            rezultat_fajl_sistema = f"Fajl '{ime_fajla}' ne postoji u fajl sistemu middleware-a."

        print("Middleware šalje zahtev serveru...")

        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.connect((SERVER_HOST, SERVER_PORT))

        server_socket.sendall(ime_fajla.encode("utf-8"))
        odgovor_servera = server_socket.recv(1024).decode("utf-8")

        server_socket.close()

        konacan_odgovor = rezultat_fajl_sistema + " " + odgovor_servera
        conn.sendall(konacan_odgovor.encode("utf-8"))