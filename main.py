import flet as ft 

# No def é tudo que mudará na minha página gerar(ou seja, cor ...)
def main(page: ft.Page):
    page.title = "Meu Primeiro app Flet"
    page.bgcolor = "blue"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Aqui dentro eu adiciono (ou seja, coloco botão,ft)
    page.add(
        ft.Text(value="Alana!!!"),
        ft.ElevatedButton('Clique aqui')
    )

ft.run(main)