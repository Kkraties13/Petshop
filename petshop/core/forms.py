"""
Forms para a aplicação de Pet Shop.
Todos os forms incluem validações no backend.
"""

from django import forms
from django.core.exceptions import ValidationError
from .models import Produto, Cliente, Venda
from datetime import datetime


class ProdutoForm(forms.ModelForm):
    """
    Form para criar/editar produtos.
    Validações implementadas:
    - nome: não pode ser vazio
    - preco: deve ser > 0
    - quantidade: deve ser >= 0 (inteiro)
    """
    
    class Meta:
        model = Produto
        fields = ['nome', 'categoria', 'preco', 'quantidade']
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome do produto',
                'required': True,
            }),
            'categoria': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Categoria',
            }),
            'preco': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Preço',
                'step': '0.01',
                'min': '0.01',
                'required': True,
            }),
            'quantidade': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Quantidade',
                'min': '0',
                'required': True,
            }),
        }

    def clean_nome(self):
        """Validação: nome não pode ser vazio"""
        nome = self.cleaned_data.get('nome', '').strip()
        if not nome:
            raise ValidationError('Nome não pode ser vazio.')
        return nome

    def clean_preco(self):
        """Validação: preço deve ser > 0"""
        preco = self.cleaned_data.get('preco')
        if preco is None:
            raise ValidationError('Preço é obrigatório.')
        if preco <= 0:
            raise ValidationError('Preço deve ser maior que zero.')
        return preco

    def clean_quantidade(self):
        """Validação: quantidade deve ser inteiro >= 0"""
        quantidade = self.cleaned_data.get('quantidade')
        if quantidade is None:
            raise ValidationError('Quantidade é obrigatória.')
        if quantidade < 0:
            raise ValidationError('Quantidade não pode ser negativa.')
        return int(quantidade)


class ClienteForm(forms.ModelForm):
    """
    Form para criar/editar clientes.
    Validações implementadas:
    - nome: obrigatório
    - email: contém @ e . (validação simples)
    """
    
    class Meta:
        model = Cliente
        fields = ['nome', 'telefone', 'email']
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome do cliente',
                'required': True,
            }),
            'telefone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Telefone',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Email',
                'required': True,
            }),
        }

    def clean_nome(self):
        """Validação: nome obrigatório"""
        nome = self.cleaned_data.get('nome', '').strip()
        if not nome:
            raise ValidationError('Nome não pode ser vazio.')
        return nome

    def clean_email(self):
        """Validação: email contém @ e . (simples)"""
        email = self.cleaned_data.get('email', '').strip()
        if not email:
            raise ValidationError('Email é obrigatório.')
        if '@' not in email:
            raise ValidationError('Email deve conter @ .')
        parts = email.split('@')
        if len(parts) != 2 or '.' not in parts[1]:
            raise ValidationError('Email deve ter domínio válido (conter .).')
        return email


class VendaForm(forms.ModelForm):
    """
    Form para registrar uma venda.
    - cliente: seleção via dropdown
    - produto: seleção via dropdown (produtos podem estar em ordem manual)
    - quantidade: quantidade a vender
    - data_venda: data da venda (pode ser escolhida)
    
    A validação de estoque acontece na view, não no form.
    """
    
    data_venda = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={
            'type': 'datetime-local',
            'class': 'form-control',
            'required': True,
        }),
        initial=datetime.now,
        label='Data da Venda'
    )
    
    class Meta:
        model = Venda
        fields = ['cliente', 'produto', 'quantidade', 'data_venda']
        widgets = {
            'cliente': forms.Select(attrs={
                'class': 'form-control',
                'required': True,
            }),
            'produto': forms.Select(attrs={
                'class': 'form-control',
                'required': True,
            }),
            'quantidade': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Quantidade',
                'min': '1',
                'required': True,
            }),
        }

    def clean_quantidade(self):
        """Validação: quantidade deve ser > 0"""
        quantidade = self.cleaned_data.get('quantidade')
        if quantidade is None:
            raise ValidationError('Quantidade é obrigatória.')
        if quantidade <= 0:
            raise ValidationError('Quantidade deve ser maior que zero.')
        return int(quantidade)
