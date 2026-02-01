# Arquivo principal para automatizar o download de artigos via Sci-Hub pelo Pyautogui

import pyautogui as pa
import time
import pandas as pd
import os
import glob

pa.PAUSE = 0.5
arquivo = pd.read_excel("papers_id.xlsx")
lista_doi = arquivo["DOI"]


def abrir_navegador():
    pa.press("win") # apertar win
    pa.write("chrome") # digitar chrome
    pa.press("enter") # apertar enter
    time.sleep(3)

def abrir_scihub():
    pa.hotkey("ctrl", "l") # seleciona a barra de navegação
    pa.write("https://www.sci-hub.in/") 
    pa.press("enter")
    time.sleep(4)

def pesquisar_doi(doi):
    pa.write(doi)
    pa.press("enter")
    time.sleep(10)

def fazer_download():
    # clicar no botão do download
    pa.click(x=1795, y=141)
    time.sleep(1)
    # dar enter (confirmar o download)
    pa.press("enter")
    # esperar uns segundos
    time.sleep(4)
    # apertar esc para fechar a janela de download do chrome
    pa.press("esc")

def pegar_ultimo_arquivo(pasta):
    list_of_files = glob.glob(os.path.join(pasta, "*")) 
    latest_file = max(list_of_files, key=os.path.getctime)
    return latest_file

def verificar_download(pasta, qtde_arquivos_antiga):
    qtde_arquivos_nova = len(os.listdir(pasta))
    nome_ultimo_arquivo = pegar_ultimo_arquivo(pasta)
    if qtde_arquivos_nova > qtde_arquivos_antiga:
        erro = False
    else:
        erro = True
    return erro, nome_ultimo_arquivo

def registrar_log(erro, nome_ultimo_arquivo, doi):
    if erro:
        mensagem = f"{doi}: erro\n"
    else:
        mensagem = f"{doi}: sucesso - Arquivo: {nome_ultimo_arquivo}\n"
    print(mensagem)
    with open("log.txt", "a") as log_texto:
        log_texto.write(mensagem)

# abrir o navegador
abrir_navegador()

pasta = r"C:\Users\joaol\Downloads\Papers"
# para cada arquivo
for doi in lista_doi:
    qtde_antiga_arquivos = len(os.listdir(pasta))

    # abrir o scihub
    abrir_scihub()

    # pesquisar o doi
    pesquisar_doi(doi)

    # fazer o download
    fazer_download()

    # verificar se o download deu certo
    erro, nome_ultimo_arquivo = verificar_download(pasta, qtde_antiga_arquivos)

    # registrar isso no log
    registrar_log(erro, nome_ultimo_arquivo, doi)