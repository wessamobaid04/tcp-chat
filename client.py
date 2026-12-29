import os
import tkinter as tk
from tkinter import scrolledtext, messagebox 
import socket
import threading

# Client class to handle GUI and connection
class ChatClient:
    def __init__(self, root):
        self.root = root
        self.root.title("TCP Chat Client")

        # Username input
        self.username_label = tk.Label(root, text="Enter your username:")
        self.username_label.pack()

        self.username_entry = tk.Entry(root)
        self.username_entry.pack()

        self.connect_button = tk.Button(root, text="Connect", command=self.connect_to_server)
        self.connect_button.pack()

        # Chat area
        self.chat_area = scrolledtext.ScrolledText(root, state='disabled', width=50, height=20)
        self.chat_area.pack(padx=10, pady=10)

        # Message entry and send button
        self.message_entry = tk.Entry(root, width=40)
        self.message_entry.pack(side=tk.LEFT, padx=(10, 0))

        self.send_button = tk.Button(root, text="Send", command=self.send_message)
        self.send_button.pack(side=tk.LEFT, padx=(5, 10))

        # ربط مفتاح "Enter" بزر "Send"
        self.message_entry.bind("<Return>", self.send_message_event)
    
        # Socket placeholder
        self.client_socket = None
        self.receive_thread = None

    # دالة لربط حدث "Enter" بزر "Send"
    def send_message_event(self, event):
        self.send_message()

    # Connect to the server
    def connect_to_server(self):
        username = self.username_entry.get()
        if not username:
            messagebox.showerror("Error", "Please enter a username!")
            return

        try:
            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect((os.environ.get("CHAT_HOST", "127.0.0.1"), int(os.environ.get("CHAT_PORT", "12345"))))
            self.client_socket.send(username.encode('utf-8'))

            # Start thread to receive messages
            self.receive_thread = threading.Thread(target=self.receive_messages)
            self.receive_thread.daemon = True
            self.receive_thread.start()

            messagebox.showinfo("Success", "Connected to the server!")
        except Exception as e:
            messagebox.showerror("Connection Error", str(e))

    # Receive messages from the server
    def receive_messages(self):
        while True:
            try:
                message = self.client_socket.recv(1024).decode('utf-8')
                if message:
                    self.chat_area.config(state='normal')
                    self.chat_area.insert(tk.END, message + '\n')
                    self.chat_area.config(state='disabled')
                    self.chat_area.yview(tk.END)
                else:
                    break
            except:
                break

    # Send a message to the server
    def send_message(self):
        message = self.message_entry.get()
        if message:
            # عرض الرسالة في منطقة الدردشة الخاصة بالعميل
            self.chat_area.config(state='normal')
            self.chat_area.insert(tk.END, f"Me: {message}\n")  # إضافة "Me" قبل الرسالة
            self.chat_area.config(state='disabled')
            self.chat_area.yview(tk.END)  # التمرير لأسفل

            try:
                # إرسال الرسالة إلى الخادم
                self.client_socket.send(message.encode('utf-8'))
                self.message_entry.delete(0, tk.END)  # مسح حقل الإدخال بعد الإرسال
            except:
                messagebox.showerror("Error", "Failed to send message")

# Main loop to run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    client = ChatClient(root)
    root.mainloop()
