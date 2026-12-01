import flet as ft
from src.models.usuario_model import Usuario

class CadastroUsuarioView(ft.View):
    def __init__(self, pg:ft.Page):
        super().__init__()

        self.pg = pg
        self.route = "/cadastro"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"
        self.bgcolor = "#F8F9FA"

        logo = ft.Image(src="img/logo_app.png",
                        width=500)

        titulo = ft.Text(value="Criar conta",
                        weight=ft.FontWeight.BOLD,
                        color="#112A30")

        subtitulo = ft.Text(value="Preencha os dados abaixo",
                            weight=ft.FontWeight.BOLD,
                            color="#112A30")

        self.novo_usuario = ft.TextField(label="Usuário",
                                      bgcolor="#F8FAFC")

        self.nova_senha = ft.TextField(label="Senha",
                                 password=True,
                                 can_reveal_password=True,
                                 bgcolor="#F8FAFC")

        botao_cadastro = ft.Button(content="Cadastrar",
                                    width=250,
                                    bgcolor="#1A535C",
                                    color="#FFFFFF",
                                    on_click=self.cadastrar)

        botao_retornar = ft.Button(content="Retornar",
                                    width=250,
                                    bgcolor="#1A535C",
                                    color="#FFFFFF",
                                    on_click=self.ir_para_login)

        container = ft.Container(
            content=ft.Column(
                controls=[
                    logo,
                    titulo,
                    subtitulo,
                    self.novo_usuario,
                    self.nova_senha,
                    botao_cadastro,
                    botao_retornar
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

    def cadastrar(self):
        usuarios = self.novo_usuario.value
        senha = self.nova_senha.value

        if usuarios == "" or senha == "":
            self.pg.show_dialog(ft.SnackBar(content="Erro ao cadastrar. Você não pode cadastrar um usuário vazio!",
                                            bgcolor="#A63A50"))
            return

        result = Usuario().cadastrar(usuarios, senha)

        if result == True:
            #SNAKBAR MOSTRANDO QUE DEU CERTO
            self.pg.show_dialog(ft.SnackBar(content="Cadastro efetuado com sucesso!", 
                                            bgcolor= "#212121"))
        else:
            self.pg.show_dialog(ft.SnackBar(content="Erro ao cadastrar. Este usuário ja está cadastrado",
                                            bgcolor="#A63A50"))

    async def ir_para_login(self):
        await self.pg.push_route("/login")