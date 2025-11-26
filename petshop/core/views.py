"""
Views da aplicação de Pet Shop.
Implementa autenticação, CRUD, lógica de vendas e ordenação manual.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.views.decorators.http import require_http_methods
from datetime import datetime

from .models import Produto, Cliente, Venda
from .forms import ProdutoForm, ClienteForm, VendaForm


# ============================================================================
# AUTENTICAÇÃO
# ============================================================================

@require_http_methods(["GET", "POST"])
def login_view(request):
    """
    View de login.
    GET: exibe formulário de login
    POST: autentica o usuário
    """
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Bem-vindo, {user.first_name or user.username}!')
            return redirect('dashboard')
        else:
            # Feedback claro: usuário inexistente ou senha incorreta
            messages.error(request, 'Usuário ou senha incorretos.')
    
    return render(request, 'login.html')


@login_required(login_url='login')
def logout_view(request):
    """
    View de logout.
    Realiza logout e redireciona para tela de login.
    """
    logout(request)
    messages.info(request, 'Você foi desconectado.')
    return redirect('login')


# ============================================================================
# DASHBOARD
# ============================================================================

@login_required(login_url='login')
def dashboard(request):
    """
    Dashboard principal.
    Exibe nome do usuário logado e links para principais funcionalidades.
    """
    context = {
        'usuario': request.user,
    }
    return render(request, 'dashboard.html', context)


# ============================================================================
# UTILITÁRIOS - ORDENAÇÃO MANUAL
# ============================================================================

def insertion_sort_produtos(produtos_list):
    """
    Implementa Insertion Sort para ordenar produtos por nome (ordem alfabética).
    
    Algoritmo: Insertion Sort
    - Simples de implementar e entender
    - Adequado para listas pequenas/médias
    - Estável (mantém ordem relativa de elementos iguais)
    - Complexidade: O(n²) pior caso, O(n) melhor caso
    
    Parâmetro:
        produtos_list: lista de objetos Produto
    
    Retorna:
        Lista ordenada alfabeticamente por nome
    
    Argumentação: Insertion Sort foi escolhido por ser prático de implementar
    manualmente e performático para o volume típico de produtos em um Pet Shop.
    """
    # Criar cópia para não modificar a lista original
    resultado = list(produtos_list)
    
    # Insertion Sort: começa do segundo elemento (índice 1)
    for i in range(1, len(resultado)):
        chave = resultado[i]  # Elemento a ser inserido
        j = i - 1
        
        # Move elementos maiores uma posição para a direita
        while j >= 0 and resultado[j].nome.lower() > chave.nome.lower():
            resultado[j + 1] = resultado[j]
            j -= 1
        
        # Insere a chave na posição correta
        resultado[j + 1] = chave
    
    return resultado


# ============================================================================
# CRUD - PRODUTOS
# ============================================================================

@login_required(login_url='login')
def produto_list(request):
    """
    Lista todos os produtos com busca por nome e alertas de estoque.
    GET: exibe lista (com filtro opcional por nome)
    """
    busca = request.GET.get('busca', '').strip()
    
    if busca:
        produtos = Produto.objects.filter(nome__icontains=busca)
    else:
        produtos = Produto.objects.all()
    
    context = {
        'produtos': produtos,
        'busca': busca,
    }
    return render(request, 'produto_list.html', context)


@login_required(login_url='login')
def produto_create(request):
    """
    Cria um novo produto.
    GET: exibe formulário
    POST: valida e salva o produto
    """
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produto criado com sucesso!')
            return redirect('produto_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ProdutoForm()
    
    return render(request, 'produto_form.html', {'form': form, 'titulo': 'Criar Produto'})


@login_required(login_url='login')
def produto_update(request, pk):
    """
    Edita um produto existente.
    GET: exibe formulário com dados do produto
    POST: valida e atualiza o produto
    """
    produto = get_object_or_404(Produto, pk=pk)
    
    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produto atualizado com sucesso!')
            return redirect('produto_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ProdutoForm(instance=produto)
    
    return render(request, 'produto_form.html', {
        'form': form,
        'titulo': f'Editar Produto - {produto.nome}',
        'produto': produto
    })


@login_required(login_url='login')
def produto_delete(request, pk):
    """
    Deleta um produto.
    GET: exibe confirmação
    POST: deleta o produto
    """
    produto = get_object_or_404(Produto, pk=pk)
    
    if request.method == 'POST':
        nome_produto = produto.nome
        produto.delete()
        messages.success(request, f'Produto "{nome_produto}" deletado com sucesso!')
        return redirect('produto_list')
    
    return render(request, 'produto_delete.html', {'produto': produto})


# ============================================================================
# CRUD - CLIENTES
# ============================================================================

@login_required(login_url='login')
def cliente_list(request):
    """
    Lista todos os clientes com busca por nome.
    GET: exibe lista (com filtro opcional por nome)
    """
    busca = request.GET.get('busca', '').strip()
    
    if busca:
        clientes = Cliente.objects.filter(nome__icontains=busca)
    else:
        clientes = Cliente.objects.all()
    
    context = {
        'clientes': clientes,
        'busca': busca,
    }
    return render(request, 'cliente_list.html', context)


@login_required(login_url='login')
def cliente_create(request):
    """
    Cria um novo cliente.
    GET: exibe formulário
    POST: valida e salva o cliente
    """
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente criado com sucesso!')
            return redirect('cliente_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ClienteForm()
    
    return render(request, 'cliente_form.html', {'form': form, 'titulo': 'Criar Cliente'})


@login_required(login_url='login')
def cliente_update(request, pk):
    """
    Edita um cliente existente.
    GET: exibe formulário com dados do cliente
    POST: valida e atualiza o cliente
    """
    cliente = get_object_or_404(Cliente, pk=pk)
    
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente atualizado com sucesso!')
            return redirect('cliente_list')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ClienteForm(instance=cliente)
    
    return render(request, 'cliente_form.html', {
        'form': form,
        'titulo': f'Editar Cliente - {cliente.nome}',
        'cliente': cliente
    })


@login_required(login_url='login')
def cliente_delete(request, pk):
    """
    Deleta um cliente.
    GET: exibe confirmação
    POST: deleta o cliente
    """
    cliente = get_object_or_404(Cliente, pk=pk)
    
    if request.method == 'POST':
        nome_cliente = cliente.nome
        cliente.delete()
        messages.success(request, f'Cliente "{nome_cliente}" deletado com sucesso!')
        return redirect('cliente_list')
    
    return render(request, 'cliente_delete.html', {'cliente': cliente})


# ============================================================================
# GESTÃO DE VENDAS
# ============================================================================

@login_required(login_url='login')
def venda_create(request):
    """
    Registra uma nova venda.
    
    Lógica de negócio crítica:
    1. Formulário obtém cliente, produto, quantidade e data
    2. Produtos são apresentados em ordem alfabética (usando insertion_sort_produtos)
    3. Na validação final (POST), verifica se há estoque suficiente
    4. Se houver estoque: dentro de uma transação (transaction.atomic):
       a) Calcula valor_total = quantidade * preço
       b) Decrementa produto.quantidade
       c) Registra a venda no banco
    5. Se não houver: exibe mensagem de erro exata:
       "Estoque insuficiente: venda não realizada."
    
    O uso de transaction.atomic garante que se algo falhar após decrementar
    o estoque, a transação inteira é revertida, mantendo consistência.
    """
    if request.method == 'POST':
        form = VendaForm(request.POST)
        
        if form.is_valid():
            cliente = form.cleaned_data['cliente']
            produto = form.cleaned_data['produto']
            quantidade = form.cleaned_data['quantidade']
            data_venda = form.cleaned_data['data_venda']
            
            # Verificar estoque ANTES de registrar a venda
            if quantidade > produto.quantidade:
                # Mensagem de erro EXATA conforme requisitos
                messages.error(request, 'Estoque insuficiente: venda não realizada.')
                return render(request, 'venda_form.html', {'form': form})
            
            # Transação atômica: garante consistência do estoque
            # Se algo falhar aqui, a transação é revertida
            try:
                with transaction.atomic():
                    # Calcula valor total
                    valor_total = quantidade * produto.preco
                    
                    # Decrementa estoque do produto
                    produto.quantidade -= quantidade
                    produto.save()
                    
                    # Registra a venda
                    venda = Venda.objects.create(
                        cliente=cliente,
                        produto=produto,
                        quantidade=quantidade,
                        valor_total=valor_total,
                        data_venda=data_venda,
                    )
                
                # Exibe resumo e redireciona
                messages.success(request, 'Venda registrada com sucesso!')
                return redirect('venda_resumo', pk=venda.pk)
            
            except Exception as e:
                messages.error(request, f'Erro ao registrar venda: {str(e)}')
                return render(request, 'venda_form.html', {'form': form})
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = VendaForm()
        # Ajusta produtos para ordem alfabética (ordenação manual)
        produtos_todos = list(Produto.objects.all())
        produtos_ordenados = insertion_sort_produtos(produtos_todos)
        
        # Atualiza o campo 'produto' do form com produtos ordenados
        form.fields['produto'].queryset = Produto.objects.filter(
            pk__in=[p.pk for p in produtos_ordenados]
        )
        # Garante que o widget respeita a ordem usando um método customizado
        # (Django renderiza na ordem do queryset, então reorganizamos)
        form.initial_produtos_order = produtos_ordenados
    
    context = {
        'form': form,
        'titulo': 'Registrar Venda',
    }
    return render(request, 'venda_form.html', context)


@login_required(login_url='login')
def venda_resumo(request, pk):
    """
    Exibe resumo de uma venda registrada.
    Mostra: cliente, produto, quantidade, valor total, data da venda.
    """
    venda = get_object_or_404(Venda, pk=pk)
    
    context = {
        'venda': venda,
    }
    return render(request, 'venda_resumo.html', context)


@login_required(login_url='login')
def venda_list(request):
    """
    Lista todas as vendas (histórico).
    """
    vendas = Venda.objects.all().order_by('-data_venda')
    
    context = {
        'vendas': vendas,
    }
    return render(request, 'venda_list.html', context)
