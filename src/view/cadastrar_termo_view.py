import flet as ft
from src.models.termos_model import Termos

class CadastrarTermoView(ft.View):
    def __init__(self, pg:ft.Page):
        super().__init__()

        self.pg = pg
        self.route = "/termo"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"
        self.bgcolor = "#F8F9FA"
        self.pg.title = "Anotaí"

        dados_usuario = self.pg.session.store.get("usuario_logado")
        self.usuario = dados_usuario.get("id_usuario") or None

        logo = ft.Image(src="img/dewey_lapis.png",
                        width=300)

        titulo = ft.Text(
                            weight=ft.FontWeight.BOLD,
                            color="#112A30",
                            size=30,
                            spans=[
                                ft.TextSpan("Cadastrar "),
                                ft.TextSpan(
                                    "Termo.",
                                    style=ft.TextStyle(
                                        bgcolor="#FFF59D",  # Amarelo estilo marca-texto
                                    )
                                ),
                            ]
                        )

        descricao = ft.Text(value="Anote uma nova palavra ou conceito, registre sua definição e associe a uma categoria para consultar depois.",
                              size=15)

        self.campo_termo = ft.TextField(label="Termo",
                                      bgcolor="#F8FAFC")

        self.campo_definicao = ft.TextField(label="Definição",
                                        bgcolor="#F8FAFC")

        self.campo_categoria = ft.TextField(label="Categoria",
                                        bgcolor="#F8FAFC")

        botao_registrar = ft.Button(content="Registrar",
                                bgcolor="#1A535C",
                                color="#FFFFFF",
                                on_click=self.incluir)

        container = ft.Container(
            content=ft.Column(
                controls=[logo, titulo, descricao, self.campo_termo, self.campo_definicao, self.campo_categoria, botao_registrar],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=15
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

    def incluir(self):
        termo = self.campo_termo.value
        definicao = self.campo_definicao.value
        categoria = self.campo_categoria.value

        if termo == "" or definicao == "" or categoria == "":
            self.pg.show_dialog(ft.SnackBar(content="Erro ao cadastrar. Você não pode cadastrar um usuário vazio.",
                                            bgcolor="#B91C1C"))
            return
        

        result = Termos().incluir(self.usuario, termo, definicao, categoria)

        if result:
            #SNAKBAR MOSTRANDO QUE DEU CERTO
            self.pg.show_dialog(ft.SnackBar(content="Pronto! O Dewey já guardou esse termo na gaveta certa.", 
                                            bgcolor= "#1A535C"))
        else:
            self.pg.show_dialog(ft.SnackBar(content="Ops! Preencha o termo e a definição antes de o Dewey anotar.",
                                            bgcolor="#B91C1C"))