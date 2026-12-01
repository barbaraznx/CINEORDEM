# CINEORDEM
# Integrante 3 - Lista e Progresso
# Responsável pelo gerenciamento dos filmes assistidos.
filmes_assistidos = []
def marcar_como_assistido(filme):
    if filme not in filmes_assistidos:
        filmes_assistidos.append(filme)
        print("Filme marcado como assistido!")
    else:
        print("Esse filme já foi marcado como assistido!")
def desmarcar_como_assistido(filme):
    if filme in filmes_assistidos:
        filmes_assistidos.remove(filme)
        print("Filme desmarcado como assistido!")
    else:
        print("Esse filme não está marcado como assistido!")


marcar_como_assistido("Barbie")
desmarcar_como_assistido("Barbie")
def gerar_lista_personalizada(filmes, filme_escolhido):
    lista_personalizada = []
    for filme in filmes: