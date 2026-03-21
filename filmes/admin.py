from django.contrib import admin
from .models import Diretor, Filme

# Registra os modelos para aparecerem no painel
admin.site.register(Diretor)
admin.site.register(Filme)