from customtkinter import * 
import threading
from socket import *
import base64
from PIL import image
import io
class MainWindow(CTk):
    def  __init__(self):
        super().__init__()
        self.geometry('400x400')
        self.label = None
        #бокове меню
        self.menu_frame =CTkFrame(self, width=30, height=300)
        self.menu_frame.pack_propagate(False)
        self.menu_frame.place(x=0,y=0)
        self.is_show_menu =False
        self.speed_animate_menu=-5
        self.btn =CTkButton(self, text="⏩", width=30, command=self.toggle_show_menu)
        self.btn.place(x=0,y=0)
        #основний інтерфейс
        self.chat = CTkScrollableFrame(self, width=350, height=280)
        self.chat.place(x=30,y=0)

        self.entry= CTkEntry(self, placeholder_text="введіть повідомлення", width=300)
        self.entry.place(x=30,y=270)
        self.btn_send=CTkButton(self, text='⏏️', width=10,height=30, font=CTkFont(size=25, weight="bold"))
        self.btn_send.place(x=300, y=270)
        self.username = "AgroPoroshenko" 
        try:
            self.sock = socket(AF_INET, SOCK_STREAM)
            self.sock.connect(('localhost', 8080))
            hello = f"Hello {self.username} приєднався до чату!"
            self.sock.send(hello.encode())
            threading.Thread(target=self.receive_messages, daemon=True).start()
        except Exception as e:
            print(f"Помилка підключення до сервера: {e}")
        self.adaptive()
    def toggle_show_menu(self):
        if self.is_show_menu:
            self.is_show_menu=False
            self.speed_animate_menu*=-1
            self.btn.configure(text="⏩")
            self.show_menu()
        else:
            self.is_show_menu=True
            self.speed_animate_menu*=-1
            self.btn.configure(text="⏪")
            self.show_menu()
            self.label = CTkLabel( self.menu_frame, text = "Введіть ім'я", font=CTkFont(size=20, weight="bold"))
            self.label.place(x=50, y=70)
            self.entry_name =CTkEntry(self.menu_frame,width=150)
            self.entry_name.place(x=50, y=100)

    def show_menu(self):
        self.menu_frame.configure(width=self.menu_frame.winfo_width()+self.speed_animate_menu)
        if not self.menu_frame.winfo_width() >=200 and self.is_show_menu:
            self.after(10, self.show_menu)
        elif self.menu_frame.winfo_width() >=40 and not self.is_show_menu:
            self.after(10, self.show_menu)
            if self.label and self.entry_name:
                self.label.destroy()
                self.entry_name.destroy()


        
    def adaptive(self):
        self.menu_frame.configure(height=self.winfo_height())
        self.chat.place(x =self.menu_frame.winfo_width(), y=0)
        self.chat.configure(width=self.winfo_width()-self.menu_frame.winfo_width()-20, 
                            height=self.winfo_height()-40)
        self.btn_send.place(x=self.winfo_width()-50, y=self.winfo_height()-40)
        
        self.entry.place(x= self.menu_frame.winfo_width(), y=self.winfo_height())
       
        self.entry.configure(width=self.winfo_width()-self.menu_frame.winfo_width()
                             -self.btn_send.winfo_width())
        self.after(50, self.adaptive)

    def add_message(self):
        self.chat.configure(state="normal")
        self.chat.insert("end",f")
        self.


            def send_message(self):
        message = self.entry.get()
        if message:
            self.add_message(f"{self.username}: {message}")
           
            data=f"TEXT@ {self.username}@{message}\n"
            try:
                self.client_socket.sendall(data.encode())
            except:
                pass
            self.entry.delete(0, 'end')

    def recv_messages(self):
        buffer = ""
        while True:
            try:
                data = self.client_soket.recv(4096).decode()
                if not data:
                    break
                buffer += data.decode
                while


    def handle_line(self, line):
        if not line:
            return
        parts = line.split


win = MainWindow()
win.mainloop()
