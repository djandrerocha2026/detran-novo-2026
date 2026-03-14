
import sqlite3
DB="database/dados.db"
def init_db():
    conn=sqlite3.connect(DB);c=conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS consultas(id INTEGER PRIMARY KEY AUTOINCREMENT,placa TEXT,renavam TEXT,resultado TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS usuarios(id INTEGER PRIMARY KEY AUTOINCREMENT,usuario TEXT,senha TEXT)")
    conn.commit()
    c.execute("SELECT * FROM usuarios")
    if not c.fetchone():
        c.execute("INSERT INTO usuarios (usuario,senha) VALUES ('admin','admin')")
    conn.commit();conn.close()

def salvar_consulta(placa,renavam,resultado):
    conn=sqlite3.connect(DB);c=conn.cursor()
    c.execute("INSERT INTO consultas (placa,renavam,resultado) VALUES (?,?,?)",(placa,renavam,resultado))
    conn.commit();conn.close()

def listar_consultas():
    conn=sqlite3.connect(DB);c=conn.cursor()
    c.execute("SELECT placa,renavam FROM consultas ORDER BY id DESC LIMIT 20")
    dados=c.fetchall();conn.close();return dados

def validar_usuario(usuario,senha):
    conn=sqlite3.connect(DB);c=conn.cursor()
    c.execute("SELECT * FROM usuarios WHERE usuario=? AND senha=?",(usuario,senha))
    user=c.fetchone();conn.close();return user
