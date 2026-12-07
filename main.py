import flet as ft
from src.view.cadastro_usuario_view import CadastroUsuarioView
from src.view.login_usuario_view import LoginUsuarioView
from src.view.principal_view import PrincipalView
from src.view.cadastrar_termo_view import CadastrarTermoView
from src.view.visualizar_termos_view import VisualizarTermosView
from src.view.buscar_termos_view import BuscarTermosView

def main(pg:ft.Page):

    def navegacao(componente):
        item_clicado = componente.control.selected_index
        if item_clicado == 0:
            pg.navigate("/principal")
        elif item_clicado == 1:
            pg.navigate("/termo")
        elif item_clicado == 2:
            pg.navigate("/visualizar")
        elif item_clicado == 3:
            pg.navigate("/buscar")
        elif item_clicado == 4:
            pg.navigate("/login")

    barra_navegacao = ft.NavigationBar(bgcolor="#FFFFFF",
                                       indicator_color="#FEF9C3",
                                        destinations=[
                                        ft.NavigationBarDestination(icon=ft.Icon(ft.Icons.HOME_OUTLINED, color="#64748B"),
                                                                    label="Início",
                                                                    selected_icon=ft.Icon(icon=ft.Icons.HOME_ROUNDED, color="#1A535C")),
                                        ft.NavigationBarDestination(icon=ft.Icon(ft.Icons.ADD_CIRCLE_OUTLINE, color="#64748B"),
                                                                    label="Cadastrar Termo",
                                                                    selected_icon=ft.Icon(icon=ft.Icons.ADD_CIRCLE, color="#1A535C")),
                                        ft.NavigationBarDestination(icon=ft.Icon(ft.Icons.MENU_BOOK_OUTLINED, color="#64748B"),
                                                                    label="Visualizar Termos",
                                                                    selected_icon=ft.Icon(icon=ft.Icons.MENU_BOOK, color="#1A535C")),
                                        ft.NavigationBarDestination(icon=ft.Icon(ft.Icons.SEARCH_OUTLINED, color="#64748B"),
                                                                    label="Buscar Termos",
                                                                    selected_icon=ft.Icon(icon=ft.Icons.SAVED_SEARCH, color="#1A535C")),
                                        ft.NavigationBarDestination(icon=ft.Icon(ft.Icons.ARROW_BACK_OUTLINED, color="#64748B"),
                                                                    label="Retornar",
                                                                    selected_icon=ft.Icon(icon=ft.Icons.ARROW_BACK, color="#1A535C")),
                                        ],
                                        on_change=navegacao
    )

    

    def roteamento(e= None):
        pg.views.clear()

        if pg.route == "/cadastro":
            tela_cadastro_usuario = CadastroUsuarioView(pg)
            pg.views.append(tela_cadastro_usuario)
        elif pg.route == "/login":
            tela_login_usuario = LoginUsuarioView(pg)
            pg.views.append(tela_login_usuario)
        elif pg.route == "/principal":
            tela_principal = PrincipalView(pg)
            tela_principal.navigation_bar = barra_navegacao
            pg.views.append(tela_principal)
        elif pg.route == "/termo":
            tela_cadastro_termo = CadastrarTermoView(pg)
            tela_cadastro_termo.navigation_bar = barra_navegacao
            pg.views.append(tela_cadastro_termo)
        elif pg.route == "/visualizar":
            tela_visualizar = VisualizarTermosView(pg)
            tela_visualizar.navigation_bar = barra_navegacao
            pg.views.append(tela_visualizar)
        elif pg.route == "/buscar":
            tela_buscar = BuscarTermosView(pg)
            tela_buscar.navigation_bar = barra_navegacao
            pg.views.append(tela_buscar)

        pg.update()

    pg.on_route_change = roteamento
    roteamento()

    pg.navigate("/login")

ft.run(main)