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
        self.title("Mensagem")
        self.configure(fg_color="#F3FAD2")
        self.geometry("1280x720")
        self.resizable(False, False)
        
    def main_window(self):
        
        self.img = PhotoImage(file=r'C:\Users\guiig\OneDrive\Documentos\VSCODE\codigos\projeto_automacao\Arquivos\vivi.png')
        self.img_label = ctk.CTkLabel(self, text=None, image=self.img)
        self.img_label.place(x=640, y=180, anchor="center")

        self.mainlabel = ctk.CTkLabel(self, text="Digite a mensagem que deseja enviar a seus clientes", text_color=("#4aefe7"), font=("Guarantia PERSONAL USE", 18))
        self.mainlabel.place(x=640, y=270, anchor="center")

        self.message_entry = ctk.CTkEntry(self, placeholder_text="Insira sua mensagem", width=300, fg_color="transparent", text_color="blue")
        self.message_entry.place(x=640, y=360, anchor="center")

        self.button = ctk.CTkButton(self, text="Editar Mensagem".upper(), width=300, corner_radius=20, command=self.ao_clicar_mensagem)
        self.button.place (x=640, y=500, anchor="center")

        self.button = ctk.CTkButton(self, text="Enviar".upper(), width=300, corner_radius=20, command=self.ao_clicar_enviar)
        self.button.place (x=640, y=550, anchor="center")

    def ao_clicar_mensagem(self):
        self.back.obter_infos_mensagem(self)

    def ao_clicar_enviar(self):
        self.back.enviar_mensagem()

if __name__ == "__main__":
    app = App()
    app.mainloop()