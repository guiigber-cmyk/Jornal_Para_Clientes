
from selenium import webdriver
from selenium.webdriver.common.by import By
#from selenium.webdriver.common.keys import Keys
import time
import pandas as pd
import sqlite3

class AutomacaoWhatsapp:

    def __init__(self):
        
        self.navegador = None

    def executar_mensagem(self):

        if self.navegador == None:
            self.navegador = webdriver.Chrome()


        #abre o whatsapp pela primeira vez, sendo necessario escanear o qr code
        self.navegador.get("https://web.whatsapp.com/")

        #timer de abertura da tela principal, a logica consiste em: enquanto o elemento citado no XPATH não for encontrado, o laço continuará operando, até que o tal elemento apareça. esse elemento consiste em uma header que só aparece após o carregamento ser efetivamente concluido
        while len(self.navegador.find_elements(By.XPATH, '//*[@id="app"]/div/div/div[3]/div/div[3]/header/header/div/div/h2/span/span/span/span')) < 1:
            time.sleep(1)
        time.sleep(2)


        #aqui, o whatsapp ja está efetivamente carregado


        #faz a conexão com o banco de dados criado com o nome e número dos clientes
        conn = sqlite3.connect(r"C:\Users\guiig\OneDrive\Documentos\VSCODE\codigos\projeto_automacao\DataBase\Clientes.db")

        #cria uma query com todos os dados da tabela clientes 
        df = pd.read_sql_query("SELECT * FROM CLIENTES", conn)

        msg = pd.read_sql_query("SELECT * FROM MENSAGEM", conn)

        #serve apenas para mostrar a tabela no codigo
        print(df)

        mensagem = msg.loc[0, 'msg']

        import urllib

        #lógica: para cada uma das linhas (0, 1, 2, 3...) no total de linhas da query (extensão .index), repita o laço uma vez
        for linha in df.index:

            #encontra a celula baseado na posição pela linha atual do laço e pelo nome da coluna
            nome = df.loc[linha, 'name']
            telefone = df.loc[linha, 'number']




            #metodo nativo do python que subsstitui uma palavra especifica de uma string por outro valor. variavel texto recebe o valor da variavel mensagem, substituindo fulano pelo nome presente na tabela
            texto = mensagem.replace("fulano", nome)

            #transforma o texto da mensagem em um formato legível para o link
            texto = urllib.parse.quote(texto)

            #link gerado inserindo o valor das variaveis telefone e texto em suas devidas posições no url. o link levará ao contato já com a mensagem digitada no campo de texto
            link = f"https://web.whatsapp.com/send?phone={telefone}&text={texto}"

            #aqui, já não é mais necessário a leitura do qrcode para acessar o whatsapp, tendo em vista que o mesmo ja foi aberto no começo o código
            self.navegador.get(link)

            #mesmo timer do inicio do código. enquanto a header não aparecer, o laço continua ativo
            while len(self.navegador.find_elements(By.XPATH, '//*[@id="app"]/div/div/div[3]/div/div[3]/header/header/div/div/h2/span/span/span/span')) < 1:
                time.sleep(1)

            time.sleep(2)

            #aqui, caso o self.navegador encontre uma div específica de erro de contato, ele quebra o laço for atual instantaneamente, partindo para o próximo contato
            if (self.navegador.find_elements(By.XPATH, '//*[@id="app"]/div/div/span[2]/div/span/div/div/div/div/div/div[1]')):
                continue

            #timer generoso para esperar o contato carregar
            #while 

            #click no botão de enviar
            self.navegador.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div/div/div[4]/div/span/div/button').click()
            time.sleep(2)