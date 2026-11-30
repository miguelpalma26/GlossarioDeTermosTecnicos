import flet as ft
from src.models.usuario_model import Usuario

class LoginUsuarioView(ft.View):
    def __init__(self, pg:ft.Page):
        super().__init__()

        self.pg = pg
        self.route = "/login"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"
        self.bgcolor = "#F8F9FA"

        logo = ft.Image(src="img/logo_app.png",
                        width=500)

        titulo = ft.Text(value="Faça sua tarefa",
                        weight=ft.FontWeight.BOLD,
                        color="#112A30")

        self.novo_usuario = ft.TextField(label="Usuário",
                                      bgcolor="#F8FAFC")

        self.nova_senha = ft.TextField(label="Senha",
                                 password=True,
                                 can_reveal_password=True,
                                 bgcolor="#F8FAFC")

        botao = ft.Button(content="Entrar",
                                    width=250,
                                    bgcolor="#1A535C",
                                    color="#FFFFFF")

        subtitulo = ft.Text(value="Não tem uma conta?",
                                    weight=ft.FontWeight.BOLD,
                                    color="#112A30")

        botao_cadastrar = ft.Button(content="Cadastre-se",
                                    width=250,
                                    bgcolor="#1A535C",
                                    color="#FFFFFF")

        linha = ft.Row(controls=[subtitulo,
                                botao_cadastrar],
                                alignment="center",
                                spacing=30)

        container = ft.Container(
            content=ft.Column(
                controls=[
                    logo,
                    titulo,
                    self.novo_usuario,
                    self.nova_senha,
                    botao,
                    linha
                ],
                # Esta linha centraliza todos os itens horizontalmente dentro da coluna:
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=15 # Opcional: ajusta o espaçamento vertical entre os itens
            ),
            padding=50,
            bgcolor="#ffffff",
            width=750,
            border_radius=10
        )

        self.controls = [container]