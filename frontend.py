import customtkinter as ctk
from tkinter import PhotoImage
import BackEnd.backend as backend

class App (ctk.CTk):
    def __init__(self):
        super().__init__()
        self.back = backend.BackEnd()
        self.window_config()
        self.main_window()


    def window_config(self):
        self.title("Cadastro")
        self.configure(fg_color="#F3FAD2")
        self.geometry("1280x720")
        self.resizable(False, False)
        
    def main_window(self):
        
        self.img = PhotoImage(file=r'C:\Users\guiig\OneDrive\Documentos\VSCODE\codigos\projeto_automacao\Arquivos\vivi.png')
        self.img_label = ctk.CTkLabel(self, text=None, image=self.img)
        self.img_label.place(x=640, y=180, anchor="center")

        self.mainlabel = ctk.CTkLabel(self, text="Insira suas informações para receber promoções especiais da nossa loja direto em seu WhatsApp!", text_color=("#4aefe7"), font=("Guarantia PERSONAL USE", 18))
        self.mainlabel.place(x=640, y=270, anchor="center")

        self.name_entry = ctk.CTkEntry(self, placeholder_text="Insira seu nome", width=300, fg_color="transparent", text_color="blue")
        self.name_entry.place(x=640, y=360, anchor="center")

        self.number_entry = ctk.CTkEntry(self, placeholder_text="Insira seu número", width=300, fg_color="transparent", text_color="blue")
        self.number_entry.place(x=640, y=405, anchor="center")

        self.button = ctk.CTkButton(self, text="enviar".upper(), width=300, corner_radius=20, command=self.ao_clicar)
        self.button.place (x=640, y=500, anchor="center")

    def ao_clicar(self):
        self.back.obter_infos_clientes(self)

if __name__ == "__main__":
    app = App()
    app.mainloop()