import socket

target = input("Taranacak IP adresini gir: ")

print("Portlar taranıyor...\n")

for port in range(1, 101):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"Port açık: {port}")

    s.close()

print("Tarama tamamlandı.")