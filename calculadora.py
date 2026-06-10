import tkinter as tk
from tkinter import messagebox

# ---------------- FUNÇÕES ----------------

def adicionar(valor):
    display.insert(tk.END, valor)

def limpar():
    display.delete(0, tk.END)

def apagar():
    texto = display.get()
    display.delete(0, tk.END)
    display.insert(0, texto[:-1])

def inverter_sinal():
    try:
        valor = float(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(-valor))
    except:
        pass

def porcentagem():
    try:
        valor = float(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(valor / 100))
    except:
        pass

def calcular():
    try:
        expressao = display.get()
        expressao = expressao.replace("x", "*")
        expressao = expressao.replace("÷", "/")

        resultado = eval(expressao)

        display.delete(0, tk.END)
        display.insert(0, str(resultado))

    except ZeroDivisionError:
        messagebox.showerror("Erro", "Divisão por zero")
        limpar()

    except:
        messagebox.showerror("Erro", "Expressão inválida")

# ---------------- TECLADO ----------------

def teclado(event):
    tecla = event.char

    if tecla in "0123456789.+-*/":
        display.insert(tk.END, tecla)

    elif event.keysym == "Return":
        calcular()

    elif event.keysym == "BackSpace":
        apagar()

# ---------------- JANELA ----------------

janela = tk.Tk()
janela.title("Calculadora SENAI")
janela.geometry("420x620")
janela.configure(bg="#1C1C1C")
janela.resizable(False, False)

janela.bind("<Key>", teclado)

# ---------------- DISPLAY ----------------

display = tk.Entry(
    janela,
    font=("Segoe UI", 28, "bold"),
    justify="right",
    bg="#2B2B2B",
    fg="white",
    bd=0
)

display.grid(
    row=0,
    column=0,
    columnspan=4,
    padx=15,
    pady=20,
    ipady=25,
    sticky="nsew"
)

# ---------------- CORES ----------------

COR_NUMERO = "#505050"
COR_OPERADOR = "#FF9500"
COR_ESPECIAL = "#A5A5A5"

# ---------------- BOTÕES ----------------

botoes = [
    ("C", limpar, COR_ESPECIAL),
    ("⌫", apagar, COR_ESPECIAL),
    ("%", porcentagem, COR_ESPECIAL),
    ("÷", lambda: adicionar("÷"), COR_OPERADOR),

    ("7", lambda: adicionar("7"), COR_NUMERO),
    ("8", lambda: adicionar("8"), COR_NUMERO),
    ("9", lambda: adicionar("9"), COR_NUMERO),
    ("x", lambda: adicionar("x"), COR_OPERADOR),

    ("4", lambda: adicionar("4"), COR_NUMERO),
    ("5", lambda: adicionar("5"), COR_NUMERO),
    ("6", lambda: adicionar("6"), COR_NUMERO),
    ("-", lambda: adicionar("-"), COR_OPERADOR),

    ("1", lambda: adicionar("1"), COR_NUMERO),
    ("2", lambda: adicionar("2"), COR_NUMERO),
    ("3", lambda: adicionar("3"), COR_NUMERO),
    ("+", lambda: adicionar("+"), COR_OPERADOR),

    ("±", inverter_sinal, COR_ESPECIAL),
    ("0", lambda: adicionar("0"), COR_NUMERO),
    (".", lambda: adicionar("."), COR_NUMERO),
    ("=", calcular, COR_OPERADOR),
]

# ---------------- CRIAÇÃO ----------------

linha = 1
coluna = 0

for texto, comando, cor in botoes:

    btn = tk.Button(
        janela,
        text=texto,
        command=comando,
        font=("Segoe UI", 18, "bold"),
        bg=cor,
        fg="white",
        bd=0,
        activebackground=cor,
        cursor="hand2"
    )

    btn.grid(
        row=linha,
        column=coluna,
        padx=5,
        pady=5,
        sticky="nsew",
        ipadx=10,
        ipady=15
    )

    coluna += 1

    if coluna > 3:
        coluna = 0
        linha += 1

# ---------------- RESPONSIVIDADE ----------------

for i in range(4):
    janela.grid_columnconfigure(i, weight=1)

for i in range(6):
    janela.grid_rowconfigure(i, weight=1)

# ---------------- EXECUTAR ----------------

janela.mainloop()