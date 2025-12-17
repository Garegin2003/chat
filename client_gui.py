import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox


class ChatClientGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Chat Client")
        self.window.geometry("500x500")

        # --- GUI ELEMENTS ---
        self.chat_area = scrolledtext.ScrolledText(self.window, wrap=tk.WORD)
        self.chat_area.config(state='disabled')
        self.chat_area.pack(expand=True, fill='both')

        self.entry_field = tk.Entry(self.window, font=("Arial", 14))
        self.entry_field.pack(side=tk.LEFT, fill='x', expand=True)
        self.entry_field.bind("<Return>", self.send_message_event)

        self.send_button = tk.Button(self.window, text="Send", command=self.send_message)
        self.send_button.pack(side=tk.RIGHT)

        # Connection settings popup
        self.ask_connection_info()

        # Networking attributes
        self.client_socket = None
        self.nickname = None

        self.window.protocol("WM_DELETE_WINDOW", self.exit_chat)
        self.window.mainloop()

    # ========= CONNECTION SETUP =========
    def ask_connection_info(self):
        self.conn_win = tk.Toplevel(self.window)
        self.conn_win.title("Connect to Server")
        self.conn_win.geometry("300x200")
        self.conn_win.grab_set()

        tk.Label(self.conn_win, text="Nickname:").pack()
        self.nick_entry = tk.Entry(self.conn_win)
        self.nick_entry.pack()

        tk.Label(self.conn_win, text="Server IP:").pack()
        self.ip_entry = tk.Entry(self.conn_win)
        self.ip_entry.pack()

        tk.Label(self.conn_win, text="Server Port:").pack()
        self.port_entry = tk.Entry(self.conn_win)
        self.port_entry.pack()

        connect_btn = tk.Button(self.conn_win, text="Connect", command=self.connect_to_server)
        connect_btn.pack(pady=10)

    def connect_to_server(self):
        try:
            self.nickname = self.nick_entry.get()
            host = self.ip_entry.get()
            port = int(self.port_entry.get())

            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect((host, port))

            self.send_raw(f"joined the group")
            threading.Thread(target=self.receive_messages, daemon=True).start()

            self.conn_win.destroy()

        except Exception as e:
            messagebox.showerror("Error", f"Connection failed: {e}")

    # ========= NETWORK FUNCTIONS =========
    def receive_messages(self):
        while True:
            try:
                message = self.client_socket.recv(1024).decode("utf-8")
                self.show_message(message)
            except:
                break

    def send_raw(self, msg):
        full = f"{self.nickname}: {msg}"
        self.client_socket.send(full.encode("utf-8"))

    def send_message_event(self, event):
        self.send_message()

    def send_message(self):
        msg = self.entry_field.get().strip()
        if msg:
            self.send_raw(msg)
            self.entry_field.delete(0, tk.END)

    # ========= GUI HELPERS =========
    def show_message(self, msg):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, msg + "\n")
        self.chat_area.config(state='disabled')
        self.chat_area.yview(tk.END)

    # ========= EXIT =========
    def exit_chat(self):
        try:
            self.send_raw("/exit")
            self.client_socket.close()
        except:
            pass
        self.window.destroy()


if __name__ == "__main__":
    ChatClientGUI()
