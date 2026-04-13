import flet as ft
 
def main(page: ft.Page):
 
    olive = ft.Image(top=50, left=50, height=300, width=500, src="olive.png", visible=False)
    mushroom = ft.Image(top=50, left=50,height=300, width=500, src="mushroom.png", visible=False)
    peperoni = ft.Image(top=50, left=50,height=300, width=500, src="peperoni.png", visible=False)
    pizza = ft.Image(height=400, width=600, src="pizza_base.png")
 
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
 
    def toggle(e):
        peperoni.visible = peperoniswitcher.value
        mushroom.visible = mushroomswitcher.value
        olive.visible = oliveswitcher.value
        page.update()
 
    peperoniswitcher = ft.Switch(label="Add Peperoni", on_change=toggle)
    mushroomswitcher = ft.Switch(label="Add Mushroom", on_change=toggle)
    oliveswitcher = ft.Switch(label="Add Olives", on_change=toggle)
   
    page.add(
        ft.Stack([
            pizza,
            peperoni,
            mushroom,
            olive,
        ]),
        ft.Row([peperoniswitcher, mushroomswitcher, oliveswitcher], alignment=ft.MainAxisAlignment.CENTER)
    )
 
ft.run(main=main, assets_dir="assets")
 