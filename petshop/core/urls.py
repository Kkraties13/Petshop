"""
URLs da aplicação core.
"""

from django.urls import path
from . import views

urlpatterns = [
    # Autenticação
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Produtos
    path('produtos/', views.produto_list, name='produto_list'),
    path('produtos/criar/', views.produto_create, name='produto_create'),
    path('produtos/<int:pk>/editar/', views.produto_update, name='produto_update'),
    path('produtos/<int:pk>/deletar/', views.produto_delete, name='produto_delete'),
    
    # Clientes
    path('clientes/', views.cliente_list, name='cliente_list'),
    path('clientes/criar/', views.cliente_create, name='cliente_create'),
    path('clientes/<int:pk>/editar/', views.cliente_update, name='cliente_update'),
    path('clientes/<int:pk>/deletar/', views.cliente_delete, name='cliente_delete'),
    
    # Vendas
    path('vendas/', views.venda_list, name='venda_list'),
    path('vendas/criar/', views.venda_create, name='venda_create'),
    path('vendas/<int:pk>/resumo/', views.venda_resumo, name='venda_resumo'),
]
