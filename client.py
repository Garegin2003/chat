import socket
import threading
import sys

class ChatClient:
    def __init__(self, host, port, nickname):
        self.host = host
        self.port = port
        self.nickname = nickname
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client_socket.connect((self.host, self.port))
        self.send_message(f"joined the group: {self.nickname}")
        receive_thread = threading.Thread(target=self.receive_messages)
        receive_thread.start()

    def receive_messages(self):
        while True:
            try:
                message = self.client_socket.recv(1024).decode('utf-8')
                print(message)
            except:
                print("An error occurred!")
                self.client_socket.close()
                break

    def send_message(self, message):
        try:
            full_message = f"{self.nickname}: {message}"
            self.client_socket.send(full_message.encode('utf-8'))
        except:
            print("An error occurred!")

    def exit_chat(self):
        self.send_message("/exit")
        self.client_socket.close()

if __name__ == "__main__":
    nickname = input("Enter your nickname: ")
    server_address = input("Enter server local IP address: ")
    server_port = int(input("Enter server port: "))
    client = ChatClient(server_address, server_port, nickname)
    while True:
        message = input()
        sys.stdout.write("\033[F")  
        sys.stdout.write("\033[K")  
        sys.stdout.flush()
        if message.lower() == "/exit":
            client.exit_chat()

            
            break
        client.send_message(message)
