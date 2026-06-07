# dashboard.py
import tkinter as tk
from tkinter import Tk
from tkinter import font
from PIL import Image, ImageTk
from pathlib import Path
from sensor.temperature_sensor import TEMP_MAX, TEMP_MIN, obter_leitura



def iniciar_janela():
 janela = Tk() 
 janela.title("Monitoramento de temperatura")
 janela.geometry("400x600")
 janela.configure(bg="#9ad1d1")
 janela.resizable(False, False)
 

 BASE_DIR = Path(__file__).resolve().parents[2]
 imagem_path = BASE_DIR / "assets" / "capsula_remedio_fundo.png"

 imagem = Image.open(imagem_path)
 imagem = imagem.resize((150, 150))
 imagem_tk = ImageTk.PhotoImage(imagem)

 label_imagem = tk.Label(janela, image=imagem_tk, bg="#9ad1d1")
 label_imagem.pack(pady=20)
 #label_imagem.place(x=10, y=10)

 temperatura_var = tk.StringVar()
 status_var = tk.StringVar()
 data_hora_var = tk.StringVar()

 label_temperatura = tk.Label(janela, textvariable=temperatura_var, font=("Arial", 16, "bold"), bg="#9ad1d1")    
 label_temperatura.pack(pady=10)

 label_status = tk.Label(
 janela, textvariable=status_var, font=("Arial", 11),
 bg="#9ad1d1",
 fg="#333",
 )
 label_status.pack(pady=10)

 label_data_hora = tk.Label(janela, textvariable=data_hora_var, font=("Arial", 11),
 bg="#9ad1d1",
 fg="#555",
 )
 label_data_hora.pack(pady=5)

 label_faixa = tk.Label(janela, text=f"Temperatura ideal: {TEMP_MIN}°C a {TEMP_MAX}°C", font=("Arial", 10),
 bg="#9ad1d1",
 fg="#333",
 )
 label_faixa.pack(pady=5)

 def atualizar_dados():
  leitura = obter_leitura()
  temperatura_var.set(f"Temperatura: {leitura['temperatura']}°C")
  status_var.set(f"Status: {leitura['status']}")
  data_hora_var.set(f"Última leitura: {leitura['data_hora']}")

  if TEMP_MIN <= leitura['temperatura'] <= TEMP_MAX:
   label_status.config(fg="green")
  else:
   label_status.config(fg="red")

 botão_atualizar = tk.Button(janela, text="Atualizar leitura", font=("Arial", 12, "bold"), command=atualizar_dados, bg="#4CAF50", fg="white", padx=10, pady=5)
 botão_atualizar.pack(pady=20)

 atualizar_dados()  # Atualiza os dados ao iniciar a janela

 janela.mainloop()