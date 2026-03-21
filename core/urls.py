from django.contrib import admin
from django.urls import path
from filmes.views import index, editar_filme, deletar_filme, sugerir_filmes, salvar_sugestao
from filmes.views import login_view, logout_view, registro_view  # Novas views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Rotas de Autenticação
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('registro/', registro_view, name='registro'),

    # Rotas do Catálogo
    path('', index, name='index'),
    path('editar/<int:id>/', editar_filme, name='editar_filme'),
    path('deletar/<int:id>/', deletar_filme, name='deletar_filme'),
    path('sugerir/', sugerir_filmes, name='sugerir_filmes'),
    path('salvar-sugestao/<str:imdb_id>/', salvar_sugestao, name='salvar_sugestao'),
]