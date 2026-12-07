from src.database.conexao import Conexao

class Termos:
    def __init__(self):
        pass

    @staticmethod
    def incluir(id_usuario:int,termo:str,definicao:str,categoria:str) -> int:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("Erro ao conectar.")
            return None

        try:    
            cursor.execute("""
                            INSERT INTO tb_termos(id_usuario, termo, definicao, categoria)
                            VALUES (%s, %s, %s, %s)
                            """,
                            [id_usuario, termo, definicao, categoria])

            id_usuario = cursor.lastrowid

            conexao.commit()
            conexao.close()
            return id_usuario

        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            return None

    @staticmethod
    def recuperar_todos(id_usuario:int) -> list[dict]:
        conexao, cursor = Conexao().conectar()
    
        if not conexao:
            print("Erro ao conectar.")
            return None

        try:
            cursor.execute("""
                            SELECT  id_termo,
                                    tb_termos.id_usuario,
                                    termo,
                                    definicao,
                                    categoria
                            FROM tb_termos
                            WHERE tb_termos.id_usuario = %s;
                            """,
                            [id_usuario])
        
            recuperacao = cursor.fetchall()
                
            conexao.close()
                
            return recuperacao
        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            return None

    @staticmethod
    def excluir(id_termo:int) -> bool:
        conexao, cursor = Conexao().conectar()
    
        if not conexao:
            print("Erro ao conectar.")
            return None
    
        try:
            cursor.execute("""
                            DELETE FROM tb_termos
                            WHERE id_termo = %s
                            """,
                            [id_termo])
            conexao.commit()
            conexao.close()
            return True
    
        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            return None

    @staticmethod
    def buscar_por_inicio_termo(id_usuario: int, texto_busca: str) -> list[dict]:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao conectar.")
            return []
        try:
            # O '%' apenas no final garante que a palavra COMECE com texto_busca
            padrao = f"{texto_busca}%"
            cursor.execute("""
                SELECT id_termo, termo, definicao, categoria 
                FROM tb_termos 
                WHERE id_usuario = %s AND termo LIKE %s;
            """, [id_usuario, padrao])
            resultados = cursor.fetchall()
            conexao.close()
            return resultados
        except Exception as e:
            print(f"ERRO AO BUSCAR: {e}")
            return []
