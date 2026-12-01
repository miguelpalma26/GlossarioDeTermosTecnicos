import flet as ft
from src.models.termos_model import Termos

class VisualizarTermosView(ft.View):
    def __init__(self, pg:ft.Page):
        super().__init__()

        self.pg = pg
        self.route = "/visualizar"
        self.horizontal_alignment = "center"
        self.vertical_alignment = "center"
        self.bgcolor = "#F8F9FA"
        self.pg.title = "Anotaí"

        dados_usuario = self.pg.session.store.get("usuario_logado")
        self.usuario = dados_usuario.get("id_usuario") or None

        logo = ft.Image(src="img/dewey_lupa.png",
                        width=300)

        titulo = ft.Text(
                            weight=ft.FontWeight.BOLD,
                            color="#112A30",
                            size=30,
                            spans=[
                                ft.TextSpan("Visualizar "),
                                ft.TextSpan(
                                    "Termo.",
                                    style=ft.TextStyle(
                                        bgcolor="#FFF59D",  # Amarelo estilo marca-texto
                                    )
                                ),
                            ]
                        )

        descricao = ft.Text(value="Consulte, filtre e revise todos os conceitos e definições que você já salvou no Anotaí.",
                              size=15)

        self.lista_termos = []

        tabela_termos = ft.DataTable(columns=[ft.DataColumn(label="ID do Termo"),
                                                ft.DataColumn(label="Termo"),
                                                ft.DataColumn(label="Definição"),
                                                ft.DataColumn(label="Categoria"),
                                                ft.DataColumn(label="Excluir")],
                                                
                                       rows=self.lista_termos)

        container = ft.Container(
            content=ft.Column(
                controls=[logo, titulo, descricao, tabela_termos],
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

        self.atualizar()

        self.controls = [container]

    def atualizar(self):
        self.lista_termos.clear()
        termos = Termos().recuperar_todos(self.usuario)

        for termo in termos:
            id_termo = str(termo.get("id_termo"))
            termoss = str(termo.get("termo"))
            definicao = str(termo.get("definicao"))
            categoria = str(termo.get("categoria"))
            botao_excluir = ft.IconButton(ft.Icons.DELETE,
                                on_click=self.excluir,
                                key=id_termo,
                                tooltip="Excluir Categoria")
            line = ft.DataRow(cells=[
                                    ft.DataCell(ft.Text(id_termo)),
                                    ft.DataCell(ft.Text(termoss)),
                                    ft.DataCell(ft.Text(definicao)),
                                    ft.DataCell(ft.Text(categoria)),
                                    ft.DataCell(botao_excluir),
                                            ]
                                            )

            self.lista_termos.append(line)

        self.pg.update()

    def excluir(self,e):
        codigo = e.control.key
        Termos().excluir(id_usuario=codigo)
        self.atualizar()