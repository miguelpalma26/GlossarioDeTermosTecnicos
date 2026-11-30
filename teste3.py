from src.models.usuario_model import Usuario

login = Usuario().verificar("Bolsonaro", "222222")
print(login)