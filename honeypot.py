import socket
import paramiko
import logging
import threading

# Log setup
logging.basicConfig(filename="attacks.log", level=logging.INFO, format="%(asctime)s - %(message)s")

class SSHServer(paramiko.ServerInterface):
    def __init__(self, client_ip):
        self.client_ip = client_ip
    def check_auth_password(self, username, password):
        log_data = f"IP: {self.client_ip} | User: {username} | Pass: {password}"
        print(f"[!] Captured: {log_data}")
        logging.info(log_data)
        return paramiko.AUTH_FAILED
    def get_allowed_auths(self, username):
        return "password"

def handle_connection(client_socket, client_addr, host_key):
    try:
        transport = paramiko.Transport(client_socket)
        transport.add_server_key(host_key)
        transport.start_server(server=SSHServer(client_addr[0]))
    except: pass

def start():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(('', 2222))
    server_socket.listen(100)
    host_key = paramiko.RSAKey.generate(2048)
    print("[*] Honeypot running on port 2222...")
    while True:
        client_socket, client_addr = server_socket.accept()
        threading.Thread(target=handle_connection, args=(client_socket, client_addr, host_key)).start()

if __name__ == "__main__":
    start()