import requests
import pandas as pd
from datetime import datetime
import time
import logging
import os   
from dotenv import load_dotenv

logging.basicConfig(

    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='logs/projeto.log'
    
    )

load_dotenv()

url = os.getenv("API_URL")
nome_arquivo = os.getenv("NOME_ARQUIVO")

def executar_etl():

    try:
        # 1. EXTRAÇÃO
        logging.info("Extraindo dados da API...")
        API_URL = os.getenv("API_URL")
        resposta = requests.get(API_URL)
        dados = resposta.json()
        time.sleep(1)
        logging.info("Dados extraidos com sucesso!")
        time.sleep(1)

    except Exception as e:
        logging.error(f"Erro na extracao: {e}")
        return

    try:
        # 2. TRANSFORMAÇÃO
        logging.info("Limpando e transformando...")
        preco_btc = float(dados['BTCBRL']['bid'])
        data_consulta = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        time.sleep(1)
        logging.info("Transformacao concluida!")
        time.sleep(1)

    except Exception as e:
        logging.error(f"Erro na transformacao: {e}")
        return
    
    registro = {

        "moeda": "Bitcoin",
        "preco_brl": preco_btc,
        "data": data_consulta
    }

    try: 
        # 3. CARREGAMENTO
        logging.info("Salvando em Arquivo.cvs...")
        df = pd.DataFrame([registro])
        time.sleep(1)
        logging.info("Dados salvos com sucesso!")
        time.sleep(1)

    except Exception as e:
        logging.error(f"Erro no carregamento: {e}")
        return

    df.to_csv("historico_precos.csv", mode = 'a', index = False, 
    header = not pd.io.common.file_exists("historico_precos.csv"))

    for handlers in logging.getLogger().handlers:
        handlers.flush()

if __name__ == "__main__":

    while True:
        executar_etl()
        time.sleep(5)
