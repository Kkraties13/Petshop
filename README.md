# 🐾 Pet Shop Amigo Fiel - Sistema de Gerenciamento

Sistema completo em **Python + Django** para gerenciar operações de um Pet Shop, incluindo CRUD de produtos, clientes, vendas e controle de estoque com transações seguras.

---

## 📋 Índice

1. [Requisitos](#requisitos)
2. [Instalação](#instalação)
3. [Configuração](#configuração)
4. [Execução](#execução)
5. [Testes](#testes)
6. [Arquitetura](#arquitetura)
7. [Funcionalidades](#funcionalidades)
8. [Mensagens e Validações](#mensagens-e-validações)
9. [Solução de Problemas](#solução-de-problemas)

---

## 📦 Requisitos

- **Python 3.8+**
- **pip** (gerenciador de pacotes Python)
- **Git** (opcional, para versionamento)

---

## 🚀 Instalação

### 1. Clonar/Acessar o projeto

```bash
cd "c:\Users\gabri\OneDrive\Documentos\Trabalhos\Rêmulo\Quarto Bimestre 2025\ShepTop\petshop_amigo_fiel"
```

### 2. Criar ambiente virtual (recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuração

### 1. Aplicar migrações do banco de dados

```bash
python manage.py migrate
```

Este comando:
- Cria todas as tabelas necessárias (Produto, Cliente, Venda, User, etc.)
- Cria o arquivo `db.sqlite3` no diretório raiz do projeto

### 2. Criar usuário administrador

```bash
python manage.py createsuperuser
```

Ou use o usuário de teste:
- **Usuário:** `admin`
- **Senha:** `admin`

Para criar via Django shell:

```bash
python manage.py shell
>>> from django.contrib.auth.models import User
>>> User.objects.create_superuser('admin', 'admin@petshop.com', 'admin')
>>> exit()
```

### 3. Popular banco com dados iniciais (opcional)

```bash
python manage.py loaddata script_sql/initial_data.json
```

Ou manualmente via SQLite:

```bash
# Windows
sqlite3 db.sqlite3 < script_sql\seed.sql

# macOS/Linux
sqlite3 db.sqlite3 < script_sql/seed.sql
```

---

## ▶️ Execução

### Iniciar o servidor de desenvolvimento

```bash
python manage.py runserver
```

Saída esperada:

```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### Acessar a aplicação

- **URL:** `http://127.0.0.1:8000/`
- **Usuário:** `admin`
- **Senha:** `admin`
- **Admin:** `http://127.0.0.1:8000/admin/`

---

## 🧪 Testes

### Executar todos os testes

```bash
python manage.py test
```

### Executar testes específicos

```bash
# Teste de venda com estoque insuficiente
python manage.py test core.VendaTestCase.test_venda_estoque_insuficiente

# Teste de venda válida
python manage.py test core.VendaTestCase.test_venda_valida

# Teste de validações
python manage.py test core.ProdutoValidationTestCase
python manage.py test core.ClienteValidationTestCase

# Teste de ordenação (Insertion Sort)
python manage.py test core.InsertiSortTestCase.test_insertion_sort_order
```

### Testes implementados

1. **`test_venda_estoque_insuficiente`** ✓
   - Verifica se a venda é bloqueada quando estoque < quantidade solicitada
   - Confirma mensagem exata: `"Estoque insuficiente: venda não realizada."`
   - Valida que estoque e banco não são alterados

2. **`test_venda_valida`** ✓
   - Registra uma venda com estoque suficiente
   - Confirma estoque decrementado corretamente
   - Valida cálculo de valor_total

3. **`test_insertion_sort_order`** ✓
   - Testa algoritmo Insertion Sort
   - Confirma ordenação alfabética por nome

4. **`test_produto_preco_negativo`** ✓
   - Valida que preço não pode ser negativo

5. **`test_cliente_email_invalido`** ✓
   - Valida que email deve conter `@` e ponto

---

## 🏗️ Arquitetura

```
petshop_amigo_fiel/
├── petshop/
│   ├── settings.py          # Configurações Django
│   ├── urls.py              # URLs principais
│   ├── wsgi.py              # WSGI
│   └── __init__.py
├── core/
│   ├── models.py            # Models: Produto, Cliente, Venda
│   ├── forms.py             # Forms com validações
│   ├── views.py             # Views (lógica de negócio, Insertion Sort, transações)
│   ├── urls.py              # URLs da app
│   ├── admin.py             # Admin customizado
│   ├── apps.py              # Configuração da app
│   ├── tests.py             # Testes unitários
│   ├── migrations/          # Migrações do banco
│   ├── templates/           # Templates HTML
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── produto_list.html
│   │   ├── produto_form.html
│   │   ├── produto_delete.html
│   │   ├── cliente_list.html
│   │   ├── cliente_form.html
│   │   ├── cliente_delete.html
│   │   ├── venda_form.html
│   │   ├── venda_resumo.html
│   │   └── venda_list.html
│   └── static/
│       └── css/
│           └── style.css    # Estilos customizados
├── script_sql/
│   ├── seed.sql             # Script SQL (dados iniciais)
│   └── initial_data.json    # Fixture JSON (dados iniciais)
├── manage.py                # Gerenciador Django
├── requirements.txt         # Dependências
├── README.md               # Este arquivo
└── REFLEXAO.md             # Análise e reflexão do projeto
```

---

## ✨ Funcionalidades

### 1. Autenticação (Login/Logout)
- ✅ Tela de login com validação de credenciais
- ✅ Mensagens de erro claras (usuário/senha incorretos)
- ✅ Logout seguro
- ✅ Redirecionamento automático para login se sessão expirada

### 2. Dashboard
- ✅ Exibe nome do usuário logado
- ✅ Links para principais funcionalidades (Produtos, Clientes, Vendas)
- ✅ Cards informativos com ícones

### 3. Cadastro de Produtos (CRUD + Busca)
- ✅ Listar todos os produtos em tabela
- ✅ Busca por nome (filtro icontains)
- ✅ Criar novo produto
- ✅ Editar produto existente
- ✅ Deletar produto
- ✅ Validações: nome obrigatório, preço > 0, quantidade >= 0
- ✅ **Alerta de estoque baixo** (< 5 unidades): linha amarela + ícone ⚠️

### 4. Cadastro de Clientes (CRUD + Busca)
- ✅ Listar todos os clientes
- ✅ Busca por nome
- ✅ Criar novo cliente
- ✅ Editar cliente existente
- ✅ Deletar cliente
- ✅ Validações: nome obrigatório, email válido (com @.)
- ✅ Feedback via Django messages

### 5. Gestão de Vendas (Lógica Complexa)
- ✅ Formulário com seleção de cliente, produto, quantidade e data
- ✅ **Produtos listados em ordem alfabética** (Insertion Sort manual)
- ✅ Verificação de estoque ANTES de registrar venda
- ✅ **Bloqueio com mensagem exata:** `"Estoque insuficiente: venda não realizada."`
- ✅ **Transação atômica:** estoque decrementado dentro de `transaction.atomic`
- ✅ Cálculo automático de `valor_total = quantidade × preco`
- ✅ Resumo da venda após registro
- ✅ Histórico de vendas com data/hora

---

## 📝 Mensagens e Validações

### Validação de Produtos
- **Nome vazio:** "Nome não pode ser vazio."
- **Preço <= 0:** "Preço deve ser maior que zero."
- **Quantidade < 0:** "Quantidade não pode ser negativa."

### Validação de Clientes
- **Nome vazio:** "Nome não pode ser vazio."
- **Email sem @:** "Email deve conter @."
- **Domínio sem ponto:** "Email deve ter domínio válido (conter .)."

### Mensagens de Vendas
- **Sucesso:** "Venda registrada com sucesso!"
- **Estoque insuficiente:** `"Estoque insuficiente: venda não realizada."`
- **Erro genérico:** "Erro ao registrar venda: {detalhes}"

### Feedback Geral
- ✅ Sucesso (verde): "Produto criado com sucesso!"
- ❌ Erro (vermelho): Mensagens de validação
- ⚠️ Aviso (amarelo): Informações importantes

---

## 💡 Decisões Técnicas Importantes

### 1. Insertion Sort para Ordenação de Produtos

**Função:** `insertion_sort_produtos(produtos_list)` em `core/views.py`

**Por quê?**
- Simples de implementar manualmente (não usa ORM `.order_by()`)
- Adequado para lista pequena/média de produtos
- Estável (mantém ordem relativa de elementos iguais)
- Complexidade O(n²) aceitável para Pet Shop típico

**Localização:** `core/views.py`, linhas ~110-140

### 2. Transações Atômicas em Vendas

**Uso:** `transaction.atomic()` ao processar venda

**Por quê?**
- Garante consistência: se falhar após decrementar estoque, toda a transação é revertida
- Previne condição de corrida (race condition)
- Garante que estoque nunca fica inconsistente

**Localização:** `core/views.py`, `venda_create()`, função `processo_venda()`

### 3. Validações em Dois Níveis

- **Frontend (HTML5):** validação imediata, melhor UX
- **Backend (Django Forms + Models):** segurança obrigatória, confiável

**Por quê?** Nunca confiar apenas em validação de client-side

### 4. Django Messages Framework

Utilizado para feedback claro ao usuário (sucesso, erro, aviso)

---

## 🔍 Testes Manuais Recomendados

### Teste 1: Bloqueio de Venda com Estoque Insuficiente

1. Ir para **Produtos**
2. Notar um produto com quantidade < 5 (ex: Coleira com 3 unidades)
3. Ir para **Vendas → Registrar Venda**
4. Selecionar esse produto e tentar vender 5 unidades
5. **Esperado:** Mensagem `"Estoque insuficiente: venda não realizada."`
6. **Validar:** Estoque não mudou (ainda 3)

### Teste 2: Venda Bem-sucedida

1. Ir para **Vendas → Registrar Venda**
2. Selecionar cliente, produto (ex: Ração com 8), quantidade (ex: 2)
3. Clicar **Registrar Venda**
4. **Esperado:** Resumo da venda com valor_total calculado
5. **Validar:** Volta para **Produtos**, Ração agora tem 6 unidades

### Teste 3: Alerta de Estoque Baixo

1. Ir para **Produtos**
2. Procurar produto com quantidade < 5
3. **Esperado:** Linha em amarelo + ícone ⚠️ ao lado do nome

### Teste 4: Ordenação Alfabética

1. Ir para **Vendas → Registrar Venda**
2. Abrir dropdown de produtos
3. **Esperado:** Produtos em ordem alfabética (A-Z)

---

## 🐛 Solução de Problemas

### Erro: "No module named 'django'"

```bash
# Certifique-se que o ambiente virtual está ativado
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Instale as dependências
pip install -r requirements.txt
```

### Erro: "No such table: core_produto"

```bash
# Execute as migrações
python manage.py migrate
```

### Erro: "TemplateDoesNotExist"

```bash
# Verifique se a pasta templates está em:
# core/templates/
# E que o arquivo está lá (ex: base.html)
```

### Login não funciona

```bash
# Crie um novo superusuário
python manage.py createsuperuser

# Ou via shell:
python manage.py shell
>>> from django.contrib.auth.models import User
>>> User.objects.create_superuser('admin', 'admin@petshop.com', 'admin')
```

### Banco bloqueado (SQLite)

```bash
# Se aparecer "database is locked", feche o servidor e reinicie:
# Aperte CTRL+C no terminal
# Depois execute novamente:
python manage.py runserver
```

---

## 📊 Fluxo de Vendas Completo

```
1. Usuário faz login
   └─> Dashboard exibe nome do usuário

2. Usuário clica em "Nova Venda"
   └─> Formulário com cliente, produto (em ordem alfabética), qtd, data

3. Usuário preenche formulário
   └─> Validações no backend confirmam dados

4. Sistema verifica estoque
   ├─> Se quantidade > estoque
   │   └─> Mensagem: "Estoque insuficiente: venda não realizada."
   │   └─> Volta para formulário
   │
   └─> Se quantidade <= estoque
       └─> Transação atômica:
           ├─> Calcula valor_total = qtd × preço
           ├─> Decrementa estoque
           ├─> Registra venda no BD
           └─> Redireciona para resumo

5. Resumo exibe detalhes da venda
   └─> Usuário pode registrar outra venda ou voltar ao dashboard
```

---

## 📚 Referências e Documentação

- [Django Documentation](https://docs.djangoproject.com/)
- [Django ORM](https://docs.djangoproject.com/en/4.2/topics/db/models/)
- [Django Forms](https://docs.djangoproject.com/en/4.2/topics/forms/)
- [Django Transactions](https://docs.djangoproject.com/en/4.2/topics/db/transactions/)
- [Insertion Sort - Wikipedia](https://pt.wikipedia.org/wiki/Insertion_sort)

---

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais.

---

## 🤝 Suporte

Para dúvidas ou problemas, consulte:
1. O arquivo `REFLEXAO.md` para análise técnica
2. Os comentários no código (`models.py`, `views.py`, `forms.py`)
3. Os testes em `core/tests.py` para exemplos de uso

---

**Desenvolvido com ❤️ para Pet Shop Amigo Fiel**
