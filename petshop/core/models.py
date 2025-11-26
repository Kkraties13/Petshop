"""
Models para a aplicação de Pet Shop.
"""

from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class Produto(models.Model):
    """
    Model de Produto para o catálogo do Pet Shop.
    - id: auto-incrementado
    - nome: nome do produto
    - categoria: categoria do produto
    - preco: preço unitário (decimal)
    - quantidade: quantidade em estoque (inteiro)
    """
    nome = models.CharField(max_length=200, blank=False)
    categoria = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade = models.IntegerField(default=0)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-criado_em']
        verbose_name_plural = 'Produtos'

    def __str__(self):
        return f"{self.nome} ({self.quantidade} em estoque)"

    def clean(self):
        """Validações do modelo"""
        if not self.nome or self.nome.strip() == '':
            raise ValidationError({'nome': 'Nome não pode ser vazio.'})
        if self.preco <= 0:
            raise ValidationError({'preco': 'Preço deve ser maior que zero.'})
        if self.quantidade < 0:
            raise ValidationError({'quantidade': 'Quantidade não pode ser negativa.'})

    def alerta_estoque(self):
        """Retorna True se o estoque está baixo (< 5)"""
        return self.quantidade < 5


class Cliente(models.Model):
    """
    Model de Cliente.
    - id: auto-incrementado
    - nome: nome do cliente
    - telefone: telefone de contato
    - email: email do cliente (com validação simples)
    """
    nome = models.CharField(max_length=200, blank=False)
    telefone = models.CharField(max_length=20, blank=True)
    email = models.EmailField()
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['nome']
        verbose_name_plural = 'Clientes'

    def __str__(self):
        return self.nome

    def clean(self):
        """Validações do modelo"""
        if not self.nome or self.nome.strip() == '':
            raise ValidationError({'nome': 'Nome não pode ser vazio.'})
        if '@' not in self.email or '.' not in self.email.split('@')[1]:
            raise ValidationError({'email': 'Email inválido.'})


class Venda(models.Model):
    """
    Model de Venda.
    Registra transações de venda com:
    - id: auto-incrementado
    - cliente: FK para Cliente
    - produto: FK para Produto
    - quantidade: quantidade vendida
    - valor_total: valor total da venda (quantidade * preço)
    - data_venda: data e hora da venda
    
    Importante: o estoque do produto é atualizado dentro de uma transação
    atômica (transaction.atomic) na view para garantir consistência.
    """
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name='vendas')
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT, related_name='vendas')
    quantidade = models.IntegerField()
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)
    data_venda = models.DateTimeField()
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-data_venda']
        verbose_name_plural = 'Vendas'

    def __str__(self):
        return f"Venda #{self.id} - {self.cliente.nome} - {self.produto.nome}"
