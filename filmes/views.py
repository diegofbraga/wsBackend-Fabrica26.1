from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Filme
from .services import buscar_e_salvar_filme, buscar_lista_filmes, salvar_filme_por_id

# --- TELAS DE AUTENTICAÇÃO ---

def registro_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Faz o login automático após registrar
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'filmes/registro.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'filmes/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')


# --- TELAS DO CATÁLOGO ---

@login_required(login_url='login') # Se não estiver logado, chuta para a tela de login
def index(request):
    # O FILTRO MÁGICO: Traz apenas os filmes que pertencem ao usuário logado!
    filmes = Filme.objects.filter(usuario=request.user).order_by('-id')
    return render(request, 'filmes/index.html', {'filmes': filmes})

@login_required(login_url='login')
def editar_filme(request, id):
    filme = get_object_or_404(Filme, id=id, usuario=request.user)
    if request.method == 'POST':
        filme.titulo = request.POST.get('titulo')
        filme.ano = request.POST.get('ano')
        filme.save()
        return redirect('index')
    return render(request, 'filmes/editar.html', {'filme': filme})

@login_required(login_url='login')
def deletar_filme(request, id):
    filme = get_object_or_404(Filme, id=id, usuario=request.user)
    if request.method == 'POST':
        filme.delete()
    return redirect('index')

@login_required(login_url='login')
def sugerir_filmes(request):
    termo = request.GET.get('termo', '')
    if len(termo) >= 3:
        resultados = buscar_lista_filmes(termo)
        return JsonResponse({'resultados': resultados})
    return JsonResponse({'resultados': []})

@login_required(login_url='login')
def salvar_sugestao(request, imdb_id):
    salvar_filme_por_id(imdb_id, request.user)
    return redirect('index')