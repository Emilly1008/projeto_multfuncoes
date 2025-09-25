import flet as ft
import os

def main(page: ft.Page):
    page.title = "projeto Emilly"
    page.bgcolor = "pink"

    def criar_pasta(e):
        os.mkdir(text.value)
        print("Pasta criada")

    def remover_pasta(e):
        os.rmdir(text.value)
        print("Pasta removida!") 

    def criar_arquivo(e):
        texto = text.value
        try:
            open(texto, "w").close()
            informativo.value = f"Arquivo criado: '{texto}'"
        except Exception as erro:
            informativo.value = f"Erro: {erro}"
        page.update()

    arquivos = os.listdir()
    for item in arquivos:
        print(item)

    text=ft.TextField(label="digite:")

    informativo = ft.Text()

    botão = ft.ElevatedButton("Criar pasta", on_click=criar_pasta)

    botão_1= ft.ElevatedButton("Remover pasta", on_click=remover_pasta)

    botão_2= ft.ElevatedButton("Criar arquivo", on_click=criar_arquivo)

    page.add(text, botão, botão_1,botão_2, informativo)


ft.app(target=main)  