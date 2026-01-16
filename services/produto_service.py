import sqlite3
from database.db import conectar

def cadastrar_produto(
    codigo_barras,
    descricao,
    preco_custo,
    preco_venda,
    categoria,
    marca,
    quantidade
):
    try:
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO produtos (
                codigo_barras,
                descricao,
                preco_custo,
                preco_venda,
                categoria,
                marca,
                quantidade
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            codigo_barras,
            descricao,
            preco_custo,
            preco_venda,
            categoria,
            marca,
            quantidade
        ))

        conn.commit()
        conn.close()
        return True

    except sqlite3.IntegrityError:
        return False

def listar_produtos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()

    conn.close()
    return produtos

def buscar_produto_por_codigo_barras(codigo_barras):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, codigo_barras, descricao, preco_custo, preco_venda,
               categoria, marca, quantidade
        FROM produtos
        WHERE codigo_barras = ?
    """, (codigo_barras,))

    produto = cursor.fetchone()
    conn.close()
    return produto

def buscar_produtos_por_descricao(descricao):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, codigo_barras, descricao, preco_venda, quantidade
        FROM produtos
        WHERE descricao LIKE ?
    """, (f"%{descricao}%",))

    produtos = cursor.fetchall()
    conn.close()
    return produtos

def atualizar_produto(produto_id, descricao, preco_custo, preco_venda,
                      categoria, marca, quantidade):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE produtos
        SET descricao = ?, preco_custo = ?, preco_venda = ?,
            categoria = ?, marca = ?, quantidade = ?
        WHERE id = ?
    """, (
        descricao, preco_custo, preco_venda,
        categoria, marca, quantidade, produto_id
    ))

    conn.commit()
    conn.close()

def excluir_produto_por_id(produto_id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM produtos WHERE id = ?", (produto_id,))
    conn.commit()
    conn.close()