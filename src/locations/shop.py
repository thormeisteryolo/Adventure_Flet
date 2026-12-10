from dataclasses import field

import flet as ft
import itemData as iData
import main
import locations.village as village

items = [x for x in iData.consumableData]


forSale = ft.ListView(
    spacing=20,
    controls=[
        ft.Button(content=items[x])
        for x in range(len(items))
    ]
)

def shopClick(e: ft.Event[ft.Button]):
    shop.visible = False
    village.village.visible = True


shop = ft.Container(
    expand=True,
    visible=False,
    content=ft.Container(
        expand=True,
        content=ft.Column(
            controls=[
               ft.Text(value="Shop", size=24),
               ft.Divider(),
               forSale,
               ft.Divider(),
               ft.Button(content="Village", on_click=shopClick),
            ]
        )
    )
)
