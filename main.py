import flet as ft
from src.view.cadastro_usuario_view import CadastroUsuarioView
from src.view.login_usuario_view import LoginUsuarioView

def main(pg:ft.Page):

    def roteamento(e= None):
        pg.views.clear()

        if pg.route == "/cadastro":
            tela_cadastro_usuario = CadastroUsuarioView(pg)
            pg.views.append(tela_cadastro_usuario)
        elif pg.route == "/login":
            tela_login_usuario = LoginUsuarioView(pg)
            pg.views.append(tela_login_usuario)

        pg.update()

    pg.on_route_change = roteamento
    roteamento()

    pg.navigate("/login")

ft.run(main)