"""
Testes da aplicação de Pet Shop.

Testes implementados:
1. Teste de venda com estoque insuficiente - verifica se a mensagem de erro
   é exatamente "Estoque insuficiente: venda não realizada." e confirma
   que nenhuma alteração no estoque ocorre.

2. Teste de venda válida - verifica se o estoque é decrementado corretamente
   após uma venda bem-sucedida.
"""

from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from decimal import Decimal
from core.models import Produto, Cliente, Venda
from datetime import datetime


class VendaTestCase(TestCase):
    """Testes para a lógica de vendas"""
    
    def setUp(self):
        """
        Configura dados iniciais para os testes:
        - Cria um usuário de teste
        - Cria um cliente de teste
        - Cria um produto de teste com quantidade limitada
        - Faz login com o usuário
        """
        # Criar usuário
        self.user = User.objects.create_user(
            username='teste',
            password='teste123',
            first_name='Teste'
        )
        
        # Criar cliente
        self.cliente = Cliente.objects.create(
            nome='Cliente Teste',
            email='cliente@teste.com',
            telefone='11999999999'
        )
        
        # Criar produto com quantidade limitada
        self.produto = Produto.objects.create(
            nome='Ração Premium',
            categoria='Alimentos',
            preco=Decimal('50.00'),
            quantidade=3  # Apenas 3 unidades em estoque
        )
        
        # Autenticar cliente de teste
        self.client = Client()
        self.client.login(username='teste', password='teste123')
    
    def test_venda_estoque_insuficiente(self):
        """
        Teste: Verificar se a venda é bloqueada quando o estoque é insuficiente.
        
        Cenário:
        - Produto tem 3 unidades em estoque
        - Tenta-se vender 5 unidades
        - Esperado: Mensagem de erro exata "Estoque insuficiente: venda não realizada."
        - Esperado: Estoque não muda (continua 3)
        - Esperado: Nenhuma venda é registrada
        """
        # Guardar quantidade inicial
        quantidade_inicial = self.produto.quantidade
        numero_vendas_inicial = Venda.objects.count()
        
        # Tentar criar venda com estoque insuficiente
        response = self.client.post(
            reverse('venda_create'),
            data={
                'cliente': self.cliente.id,
                'produto': self.produto.id,
                'quantidade': 5,  # Mais que disponível
                'data_venda': datetime.now().strftime('%Y-%m-%dT%H:%M'),
            },
            follow=True
        )
        
        # Verificar se a mensagem de erro é exata
        messages = list(response.context.get('messages', []))
        erro_encontrado = False
        for message in messages:
            if str(message) == 'Estoque insuficiente: venda não realizada.':
                erro_encontrado = True
                break
        
        self.assertTrue(
            erro_encontrado,
            f"Mensagem de erro esperada não encontrada. Mensagens recebidas: {messages}"
        )
        
        # Verificar se nenhuma venda foi registrada
        numero_vendas_atual = Venda.objects.count()
        self.assertEqual(
            numero_vendas_inicial,
            numero_vendas_atual,
            "Uma venda foi registrada mesmo com estoque insuficiente"
        )
        
        # Verificar se o estoque não foi alterado
        self.produto.refresh_from_db()
        self.assertEqual(
            self.produto.quantidade,
            quantidade_inicial,
            "O estoque foi alterado mesmo com a venda bloqueada"
        )
    
    def test_venda_valida(self):
        """
        Teste: Verificar se uma venda válida é processada corretamente.
        
        Cenário:
        - Produto tem 3 unidades em estoque, preço R$ 50,00
        - Vende-se 2 unidades
        - Esperado: Estoque diminui para 1 (3 - 2)
        - Esperado: Venda é registrada com valor_total = 2 * 50 = R$ 100,00
        - Esperado: Página redireciona para resumo da venda
        """
        # Guardar quantidade inicial
        quantidade_inicial = self.produto.quantidade
        
        # Criar venda válida
        response = self.client.post(
            reverse('venda_create'),
            data={
                'cliente': self.cliente.id,
                'produto': self.produto.id,
                'quantidade': 2,
                'data_venda': datetime.now().strftime('%Y-%m-%dT%H:%M'),
            },
            follow=True
        )
        
        # Verificar se foi redirecionado para o resumo da venda (sucesso)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            'venda_resumo' in response.resolver_match.url_name or
            response.resolver_match.url_name == 'venda_resumo',
            "Não redirecionou para a página de resumo"
        )
        
        # Verificar se a venda foi registrada
        venda = Venda.objects.latest('id')
        self.assertEqual(venda.cliente.id, self.cliente.id)
        self.assertEqual(venda.produto.id, self.produto.id)
        self.assertEqual(venda.quantidade, 2)
        self.assertEqual(venda.valor_total, Decimal('100.00'))
        
        # Verificar se o estoque foi decrementado corretamente
        self.produto.refresh_from_db()
        self.assertEqual(
            self.produto.quantidade,
            quantidade_inicial - 2,
            "O estoque não foi decrementado corretamente"
        )


class InsertiSortTestCase(TestCase):
    """Testes para a função de ordenação manual (Insertion Sort)"""
    
    def setUp(self):
        """Criar produtos para teste de ordenação"""
        self.produtos = []
        nomes = ['Zebra', 'Ação', 'Bola', 'Cama']
        for nome in nomes:
            p = Produto.objects.create(
                nome=nome,
                categoria='Teste',
                preco=Decimal('10.00'),
                quantidade=10
            )
            self.produtos.append(p)
    
    def test_insertion_sort_order(self):
        """
        Teste: Verificar se o Insertion Sort ordena corretamente por nome.
        """
        from core.views import insertion_sort_produtos
        
        # Importar função de ordenação
        produtos_ordenados = insertion_sort_produtos(self.produtos)
        
        # Verificar ordem alfabética
        nomes_esperados = ['Ação', 'Bola', 'Cama', 'Zebra']
        nomes_obtidos = [p.nome for p in produtos_ordenados]
        
        self.assertEqual(
            nomes_obtidos,
            nomes_esperados,
            f"Produtos não estão ordenados alfabeticamente. Obtido: {nomes_obtidos}"
        )


class ProdutoValidationTestCase(TestCase):
    """Testes para validações de produto"""
    
    def setUp(self):
        self.client = Client()
        # Criar usuário para testes
        self.user = User.objects.create_user(
            username='teste',
            password='teste123'
        )
        self.client.login(username='teste', password='teste123')
    
    def test_produto_preco_negativo(self):
        """Teste: Preço não pode ser negativo"""
        response = self.client.post(
            reverse('produto_create'),
            data={
                'nome': 'Produto Teste',
                'categoria': 'Teste',
                'preco': -10.00,
                'quantidade': 5,
            }
        )
        
        # Verificar se a criação foi rejeitada
        self.assertEqual(Produto.objects.count(), 0)


class ClienteValidationTestCase(TestCase):
    """Testes para validações de cliente"""
    
    def setUp(self):
        self.client = Client()
        # Criar usuário para testes
        self.user = User.objects.create_user(
            username='teste',
            password='teste123'
        )
        self.client.login(username='teste', password='teste123')
    
    def test_cliente_email_invalido(self):
        """Teste: Email deve conter @ e ponto"""
        response = self.client.post(
            reverse('cliente_create'),
            data={
                'nome': 'Cliente Teste',
                'email': 'clienteinvalido',
                'telefone': '11999999999',
            }
        )
        
        # Verificar se a criação foi rejeitada
        self.assertEqual(Cliente.objects.count(), 0)
