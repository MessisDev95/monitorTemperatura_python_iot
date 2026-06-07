import random
from datetime import datetime

# Temperatura ideal para vacinas/medicamentos
TEMP_MIN = 2
TEMP_MAX = 8



# Função para simular leitura do sensor
def ler_temperatura():
    return round(random.uniform(0, 12), 1)

def verificar_status(temperatura):
    if TEMP_MIN <= temperatura <= TEMP_MAX:
        return "Temperatura OK"
    return "ALERTA! Temperatura fora do padrão"

# Função para salvar os dados temporaria em um arquivo de texto
def salvar_dados(temperatura, status):
    with open("historico_temperaturas.txt", "a") as arquivo:
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        arquivo.write(f"{data_hora} | {temperatura}°C | {status}\n")


def obter_leitura():
    temperatura = ler_temperatura()
    status = verificar_status(temperatura)
    data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    salvar_dados(temperatura, status)

    return {
        "temperatura": temperatura,
        "status": status,
        "data_hora": data_hora,
    }