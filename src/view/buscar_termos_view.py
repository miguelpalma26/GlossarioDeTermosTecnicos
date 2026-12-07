import flet as ft
from src.models.termos_model import Termos

class BuscarTermosView(ft.View):
    def __init__(self, pg:ft.Page):
        super().__init__()

        self.pg = pg
        self.route = "/buscar"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"
        self.bgcolor = "#F8F9FA"
        self.pg.title = "Anotaí"

        dados_usuario = self.pg.session.store.get("usuario_logado")
        self.usuario = dados_usuario.get("id_usuario") or None

        logo = ft.Image(src="img/dewey_procura.png",
                        width=300)

        titulo = ft.Text(
                            weight=ft.FontWeight.BOLD,
                            color="#112A30",
                            size=30,
                            spans=[
                                ft.TextSpan("Encontre e "),
                                ft.TextSpan(
                                    "Grife.",
                                    style=ft.TextStyle(
                                        bgcolor="#FFF59D",  # Amarelo estilo marca-texto
                                    )
                                ),
                            ]
                        )

        descricao = ft.Text(value="Digite as primeiras letras do termo ou definição para localizar o significado em tempo real.",
                              size=15)

        container = ft.Container(
            content=ft.Column(
                controls=[logo, titulo, descricao],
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