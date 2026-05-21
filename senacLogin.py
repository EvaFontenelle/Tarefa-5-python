import tkinter as tk
from Verificadores.VerificaCredenciais import verificarCredenciais

pagina = tk.Tk()

pagina.title("Teste")
pagina.geometry("300x200")

titulo = tk.Label(
    pagina,
    text="Login Senac"
)
titulo.pack()

entradaUsuario = tk.Entry(pagina)
entradaUsuario.pack()

entradaSenha = tk.Entry(
    pagina,
    show="*"
)
entradaSenha.pack()

textoResultado = tk.Label(
    pagina,
    text=""
)
textoResultado.pack()

botaoEntrar = tk.Button(
    pagina,
    text="Entrar",

    command=lambda: verificarCredenciais(
        entradaUsuario,
        entradaSenha,
        textoResultado
    )
)
botaoEntrar.pack()

pagina.mainloop()