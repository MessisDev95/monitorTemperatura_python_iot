# dashboard.py
import tkinter as tk
from tkinter import Tk
from PIL import Image, ImageTk
from pathlib import Path

def iniciar_janela():
 janela = Tk() 
 janela.title("Monitoramento")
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
 janela.mainloop()