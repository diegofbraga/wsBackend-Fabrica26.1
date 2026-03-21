import requests
from .models import Filme, Diretor

OMDB_API_KEY = 'suaOMDBchaveaqui'

def buscar_e_salvar_filme(titulo):
    url = f"http://www.omdbapi.com/?t={titulo}&apikey={OMDB_API_KEY}"
    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()
        if dados.get('Response') == 'True':
            diretor_nome = dados.get('Director', 'Desconhecido').split(',')[0]
            diretor_obj, _ = Diretor.objects.get_or_create(nome=diretor_nome)

            filme_obj, _ = Filme.objects.get_or_create(
                titulo=dados.get('Title'),
                defaults={
                    'ano': dados.get('Year'),
                    'diretor': diretor_obj,
                    'poster_url': dados.get('Poster')
                }
            )
            return filme_obj
    return None

# FUNÇÃO 2: Traz apenas a lista de resultados para a barra flutuante
def buscar_lista_filmes(termo):
    url = f"http://www.omdbapi.com/?s={termo}&apikey={OMDB_API_KEY}"
    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()

        print("RETORNO DA OMDB PARA A BUSCA:", dados)
        if dados.get('Response') == 'True':
            return dados.get('Search')
    return []


def salvar_filme_por_id(imdb_id, usuario):
    url = f"http://www.omdbapi.com/?i={imdb_id}&apikey={OMDB_API_KEY}"
    resposta = requests.get(url)

    if resposta.status_code == 200:
        dados = resposta.json()
        if dados.get('Response') == 'True':
            diretor_nome = dados.get('Director', 'Desconhecido').split(',')[0]
            diretor_obj, _ = Diretor.objects.get_or_create(nome=diretor_nome)

            filme_obj, _ = Filme.objects.get_or_create(
                titulo=dados.get('Title'),
                defaults={
                    'ano': dados.get('Year'),
                    'diretor': diretor_obj,
                    'poster_url': dados.get('Poster'),
                    'usuario': usuario
                }
            )

            filme_obj.usuario = usuario
            filme_obj.save()

            return filme_obj
    return None