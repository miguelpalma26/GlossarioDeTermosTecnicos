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

        descricao = ft.Text(value="Digite as primeiras letras do termo para localizar o significado em tempo real.",
                              size=15)

         # Campo de busca em tempo real
        self.campo_busca = ft.TextField(hint_text="Digite para buscar...",
                                        prefix_icon=ft.Icons.SEARCH,
                                        border_radius=10,
                                        width=600,
                                        on_change=self.filtrar_termos  # Dispara a cada letra digitada
                                    )

        # Tabela para exibir os resultados
        self.tabela_resultados = ft.DataTable(width=650,
                                              columns=[
                                                  ft.DataColumn(ft.Text("Termo", weight=ft.FontWeight.BOLD)),
                                                  ft.DataColumn(ft.Text("Definição", weight=ft.FontWeight.BOLD)),
                                                  ft.DataColumn(ft.Text("Categoria", weight=ft.FontWeight.BOLD)),
                                              ],
                                              rows=[]
                                          )

        container = ft.Container(
            content=ft.Column(
                controls=[logo, titulo, descricao, self.campo_busca, self.tabela_resultados],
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

    def filtrar_termos(self, e):
        texto = e.control.value.strip()
        self.tabela_resultados.rows.clear()

        if texto and self.usuario:
            # Chama o novo método que filtra apenas o início do termo
            resultados = Termos.buscar_por_inicio_termo(self.usuario, texto)
            for item in resultados:
                self.tabela_resultados.rows.append(
                    ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(item["termo"])),
                            ft.DataCell(ft.Text(item["definicao"])),
                            ft.DataCell(ft.Text(item["categoria"])),
                        ]
                    )
                )

        self.pg.update()