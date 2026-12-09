-- Modelo dimensional MercadoFacil
-- Modelo estrela (Star Schema)
-- Dialeto: PostgreSQL

-- =========================================
-- 1. DIMENSÃO USUÁRIO
-- =========================================

CREATE TABLE DIM_USUARIO (
    usuario_sk BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    usuario_id BIGINT NOT NULL UNIQUE
);

-- =========================================
-- 2. DIMENSÃO PRODUTO
-- =========================================

CREATE TABLE DIM_PRODUTO (
    produto_sk BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    produto_id BIGINT NOT NULL UNIQUE,
    categoria VARCHAR(100) NOT NULL,
    marca VARCHAR(100),
    titulo VARCHAR(255)
);

-- =========================================
-- 3. DIMENSÃO TEMPO
-- =========================================

CREATE TABLE DIM_TEMPO (
    data_sk INTEGER PRIMARY KEY,
    data_completa DATE NOT NULL UNIQUE,
    ano INTEGER NOT NULL,
    mes INTEGER NOT NULL,
    dia INTEGER NOT NULL
);

-- =========================================
-- 4. DIMENSÃO TIPO DE EVENTO
-- =========================================

CREATE TABLE DIM_TIPO_EVENTO (
    tipo_evento_sk BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    tipo_evento VARCHAR(50) NOT NULL UNIQUE
);

-- =========================================
-- 5. TABELA FATO EVENTO
-- =========================================

CREATE TABLE FATO_EVENTO (
    evento_id VARCHAR(100) PRIMARY KEY,
    usuario_sk BIGINT NOT NULL,
    produto_sk BIGINT NOT NULL,
    data_sk INTEGER NOT NULL,
    tipo_evento_sk BIGINT NOT NULL,
    valor DECIMAL(15,2) NOT NULL DEFAULT 0,
    quantidade INTEGER NOT NULL DEFAULT 1,

    CONSTRAINT fk_evento_usuario
        FOREIGN KEY (usuario_sk)
        REFERENCES DIM_USUARIO(usuario_sk),

    CONSTRAINT fk_evento_produto
        FOREIGN KEY (produto_sk)
        REFERENCES DIM_PRODUTO(produto_sk),

    CONSTRAINT fk_evento_tempo
        FOREIGN KEY (data_sk)
        REFERENCES DIM_TEMPO(data_sk),

    CONSTRAINT fk_evento_tipo
        FOREIGN KEY (tipo_evento_sk)
        REFERENCES DIM_TIPO_EVENTO(tipo_evento_sk)
);

-- =========================================
-- 6. CONSULTA ANALÍTICA
-- Pergunta: qual é a receita por categoria?
-- =========================================

SELECT
    p.categoria,
    SUM(f.valor) AS receita_total
FROM FATO_EVENTO f
INNER JOIN DIM_PRODUTO p
    ON f.produto_sk = p.produto_sk
INNER JOIN DIM_TIPO_EVENTO t
    ON f.tipo_evento_sk = t.tipo_evento_sk
WHERE t.tipo_evento = 'purchase'
GROUP BY p.categoria
ORDER BY receita_total DESC, p.categoria ASC;