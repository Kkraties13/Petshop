"""
Admin configuration for core app.
"""

from django.contrib import admin
from .models import Produto, Cliente, Venda

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'categoria', 'preco', 'quantidade', 'criado_em']
    search_fields = ['nome', 'categoria']
    list_filter = ['categoria', 'criado_em']
    
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nome', 'telefone', 'email', 'criado_em']
    search_fields = ['nome', 'email']
    list_filter = ['criado_em']

@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    list_display = ['id', 'cliente', 'produto', 'quantidade', 'valor_total', 'data_venda']
    search_fields = ['cliente__nome', 'produto__nome']
    list_filter = ['data_venda', 'cliente']
    readonly_fields = ['criado_em']
