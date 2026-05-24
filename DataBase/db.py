import sqlite3

class DataBase():
    def __init__(self):
        
        self.conn = sqlite3.connect(r"C:\Users\guiig\OneDrive\Documentos\VSCODE\codigos\projeto_automacao\DataBase\Clientes.db")
        self.cursor = self.conn.cursor()
        self.create_table()


    def create_table(self):
        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS clientes (
                name VARCHAR(20) NOT NULL,
                number VARCHAR(50) NOT NULL UNIQUE)
""")
        
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS mensagem (
            msg TEXT)
    """)
        
        self.cursor.execute("SELECT * FROM mensagem")
        if not self.cursor.fetchone():
            self.cursor.execute("INSERT INTO mensagem (msg) VALUES ('')")

        self.conn.commit()
