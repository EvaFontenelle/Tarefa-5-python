import webbrowser

def verificarCredenciais(
        entradaUsuario,
        entradaSenha,
        textoResultado
):

    usuario = entradaUsuario.get()
    senha = entradaSenha.get()
    
    if usuario == "Thais" and senha == "Thai1234":

        textoResultado.config(
            text = "Login realizado!"
        )

        link = "https://www.mg.senac.br/"

        webbrowser.open(link)

    else:

        textoResultado.config(
            text = "Credenciais incorretas, tente novamente!"
        )