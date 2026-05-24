import DataBase.db as db
from tkinter import messagebox
import sys
sys.path.append(r'C:\Users\guiig\OneDrive\Documentos\VSCODE\codigos\projeto_automacao\AutomacaoWhatsApp')
import automacao_whatsapp as automacao



class BackEnd():
    def __init__(self):
        
        self.database = db.DataBase()
        self.bot = automacao.AutomacaoWhatsapp() 

    def obter_infos_clientes(self, frontend):
        nome = frontend.name_entry.get()
        numero = frontend.number_entry.get()

        if nome == "" or numero == "":
            messagebox.showwarning("Atenção", "Todos os campos são obrigatórios!")
            return
        
        if not numero.isdigit():
            messagebox.showwarning("Atenção", "O número deve conter apenas dígitos!")
            return
    

        if not numero.startswith("55"):
            numero = "55" + numero

        if len(numero) != 13:
            messagebox.showwarning("Atenção", "Insira um número válido")
            return

        self.database.cursor.execute("""SELECT number FROM clientes WHERE number = ?""", (numero,))
        
        resultado = self.database.cursor.fetchall()

        if len(resultado) >= 1:
            messagebox.showwarning("Atenção", "Número já cadastrado!")
            return



        self.database.cursor.execute("""
                               
            INSERT INTO Clientes (name, number)
            VALUES (?, ?)""", (nome, numero))
        self.database.conn.commit()
        messagebox.showinfo("Aviso", "Número cadastrado com sucesso!")
        return
    

    def obter_infos_mensagem(self, frontendmsg):

        mensagem = frontendmsg.message_entry.get()

        if mensagem == "": 
            messagebox.showwarning("Atenção", "Insira uma mensagem!")
            return
        
        self.database.cursor.execute("""

            UPDATE mensagem SET msg = ?""", (mensagem,))
        
        self.database.conn.commit()
        messagebox.showinfo("Aviso", "Mensagem registrada!")
        return
    
    def enviar_mensagem(self):

        self.bot.executar_mensagem()

        messagebox.showinfo("Aviso", "Enviando mensagem para clientes")
        return

