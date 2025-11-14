import sqlite3
from config import DB_PATH

def criar_banco():
    conexao = sqlite3.connect(DB_PATH)
    cursor = conexao.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS jogadores(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT UNIQUE,
        pontuacao INTEGER DEFAULT 0,
        data TEXT
    );""")
    conexao.commit()
    conexao.close()

def registrar_jogador(nome):
    conexao = sqlite3.connect(DB_PATH)
    cursor = conexao.cursor()
    cursor.execute('INSERT OR IGNORE INTO jogadores (nome,pontuacao) VALUES(?,0)', (nome,))
    conexao.commit()
    conexao.close()

def atualizar_pontuacao(nome, pontuacao):
    conexao = sqlite3.connect(DB_PATH)
    cursor = conexao.cursor()
    cursor.execute('UPDATE jogadores SET pontuacao = MAX(pontuacao, ?) WHERE nome = ?', (pontuacao, nome))
    conexao.commit()
    conexao.close()

def obter_ranking(limit=10):
    conexao = sqlite3.connect(DB_PATH)
    cursor = conexao.cursor()
    cursor.execute('SELECT nome, pontuacao FROM jogadores ORDER BY pontuacao DESC LIMIT ?', (limit,))
    rows = cursor.fetchall()
    conexao.close()
    return rows
