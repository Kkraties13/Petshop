-- ============================================================================
-- Script SQL: Schema e Dados Iniciais
-- Pet Shop Amigo Fiel
-- ============================================================================
-- 
-- Este script cria as tabelas e popula com dados iniciais.
-- Para usar: python manage.py loaddata fixtures/initial_data.json
-- Ou execute manualmente no SQLite: sqlite3 db.sqlite3 < script_sql/seed.sql
--
-- ============================================================================

-- Tabelas (criadas automaticamente pelo Django após: python manage.py migrate)

-- core_produto
CREATE TABLE IF NOT EXISTS core_produto (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(200) NOT NULL,
    categoria VARCHAR(100),
    preco DECIMAL(10, 2) NOT NULL,
    quantidade INTEGER NOT NULL DEFAULT 0,
    criado_em DATETIME NOT NULL,
    atualizado_em DATETIME NOT NULL
);

-- core_cliente
CREATE TABLE IF NOT EXISTS core_cliente (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(200) NOT NULL,
    telefone VARCHAR(20),
    email VARCHAR(254) NOT NULL,
    criado_em DATETIME NOT NULL,
    atualizado_em DATETIME NOT NULL
);

-- core_venda
CREATE TABLE IF NOT EXISTS core_venda (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER NOT NULL,
    produto_id INTEGER NOT NULL,
    quantidade INTEGER NOT NULL,
    valor_total DECIMAL(10, 2) NOT NULL,
    data_venda DATETIME NOT NULL,
    criado_em DATETIME NOT NULL,
    FOREIGN KEY (cliente_id) REFERENCES core_cliente(id),
    FOREIGN KEY (produto_id) REFERENCES core_produto(id)
);

-- ============================================================================
-- Dados Iniciais
-- ============================================================================

-- Inserir 3 Produtos
INSERT OR IGNORE INTO core_produto 
(nome, categoria, preco, quantidade, criado_em, atualizado_em) 
VALUES 
('Ração Premium Cães 15kg', 'Alimentos', 150.00, 8, datetime('now'), datetime('now')),
('Coleira Ajustável', 'Acessórios', 35.50, 3, datetime('now'), datetime('now')),
('Brinquedo Mordedor', 'Brinquedos', 25.00, 15, datetime('now'), datetime('now'));

-- Inserir 3 Clientes
INSERT OR IGNORE INTO core_cliente 
(nome, telefone, email, criado_em, atualizado_em) 
VALUES 
('João Silva', '11988776655', 'joao.silva@email.com', datetime('now'), datetime('now')),
('Maria Santos', '11987654321', 'maria.santos@email.com', datetime('now'), datetime('now')),
('Carlos Oliveira', '11999998888', 'carlos.oliveira@email.com', datetime('now'), datetime('now'));

-- ============================================================================
-- Notas sobre a criação de usuário
-- ============================================================================
-- Para criar usuário admin via Django shell:
-- 
-- python manage.py shell
-- >>> from django.contrib.auth.models import User
-- >>> User.objects.create_superuser('admin', 'admin@petshop.com', 'admin')
-- >>> exit()
--
-- Ou use:
-- python manage.py createsuperuser
--
-- ============================================================================
