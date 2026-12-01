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
        self.pg.title = "Anotaí"

        logo = ft.Image(src="img/logo_app.png",
                        width=500)

        titulo = ft.Text(value="Faça seu login",
                        weight=ft.FontWeight.BOLD,
                        color="#112A30")

        self.usuario = ft.TextField(label="Usuário",
                                      bgcolor="#F8FAFC")

        self.senha = ft.TextField(label="Senha",
                                 password=True,
                                 can_reveal_password=True,
                                 bgcolor="#F8FAFC")

        botao = ft.Button(content="Entrar",
                                    width=250,
                                    bgcolor="#1A535C",
                                    color="#FFFFFF",
                                    on_click=self.verificar)

        subtitulo = ft.Text(value="Não tem uma conta?",
                                    weight=ft.FontWeight.BOLD,
                                    color="#112A30")

        botao_cadastrar = ft.Button(content="Cadastre-se",
                                    width=250,
                                    bgcolor="#1A535C",
                                    color="#FFFFFF",
                                    on_click=self.ir_para_cadastrar)

        linha = ft.Row(controls=[subtitulo,
                                botao_cadastrar],
                                alignment="center",
                                spacing=30)

        container = ft.Container(
            content=ft.Column(
                controls=[
                    logo,
                    titulo,
                    self.usuario,
                    self.senha,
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
                        border_radius=10,
                        # Adicione a propriedade shadow abaixo:
                        shadow=ft.BoxShadow(
                            spread_radius=1,
                            blur_radius=15,
                            color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK), # Sombra suave (10% de opacidade)
                            offset=ft.Offset(0, 4), # Deslocamento (x=0, y=4 pixels para baixo)
        )
        )

        self.controls = [container]

    async def ir_para_cadastrar(self):
        await self.pg.push_route("/cadastro")
        
    async def verificar(self):
        usuarios = self.usuario.value
        senhas = self.senha.value

        result = Usuario().verificar(usuarios, senhas)

        if result:
            #SNAKBAR MOSTRANDO QUE DEU CERTO
            self.pg.show_dialog(ft.SnackBar(content="Login efetuado com sucesso!", 
                                            bgcolor= "#1A535C"))
            self.pg.session.store.set("usuario_logado", result)
            self.pg.navigate("/principal")
        else:
            self.pg.show_dialog(ft.SnackBar(content="Erro ao entrar. O usuário ou senha não é válido.",
                                            bgcolor="#B91C1C"))