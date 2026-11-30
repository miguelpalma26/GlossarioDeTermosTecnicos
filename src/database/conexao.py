import mysql.connector

class Conexao:
    def __init__(self):
        pass

    @staticmethod
    def conectar():
        try:
            #Criar a conexão com banco de dados MySQL
            conexao = mysql.connector.connect(host="localhost",
                                            port=3306,
                                            user="root",
                                            password="root",
                                            database="glossario")
            cursor = conexao.cursor(dictionary=True)

            return conexao, cursor
        except Exception as e:
            print(f"ERRO: {e}")
            return None, None