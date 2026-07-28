import socket
from multiprocessing.dummy import Pool
print("PORT SCANNER")
target = input("Select target: ")
print("[*]Starting port scanner...")
def scan_port(port):
    try:
        socket.create_connection((target, port), timeout = 0.5)
        print(f"[+]Port{port} is opening!")
    except:
        pass
Pool(300).map(scan_port,range(1,65536))