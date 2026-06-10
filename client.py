import socket
import threading
import time

MIDDLEWARE_HOST = "127.0.0.1"
MIDDLEWARE_PORT = 8000


def asinhroni_zahtev(ime_fajla):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((MIDDLEWARE_HOST, MIDDLEWARE_PORT))

    print(f"Klijent šalje asinhroni zahtev za fajl: {ime_fajla}")
    client.sendall(ime_fajla.encode("utf-8"))

    odgovor = client.recv(1024).decode("utf-8")
    print(f"\nKlijent je dobio odgovor: {odgovor}")

    client.close()


ime_fajla = "data.txt"

nit = threading.Thread(target=asinhroni_zahtev, args=(ime_fajla,))
nit.start()

while nit.is_alive():
    print("Klijent nastavlja da radi...")
    time.sleep(1)

nit.join()

print("Klijent je završio rad.")