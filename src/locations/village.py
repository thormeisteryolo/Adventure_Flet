import flet as ft

import main
import locations.shop as shop
import locations.path as path

def ShopClick(e: ft.Event[ft.Button]):
    village.visible=False
    shop.shop.visible=True
    main.playerData["currentloc"] = "shop"

def PathClick(e: ft.Event[ft.Button]):
    village.visible=False
    

village = ft.Container(
    expand=True,
    visible=False,
    content = ft.Column(
        expand=True,
        controls=[
            ft.Text(value="The Village", size=24),
            ft.Divider(),
            ft.Row(
                controls=[
                   ft.Button(content="Shop", on_click=ShopClick),
                   ft.Button(content="Path", on_click=PathClick)
                ],
            ),
        ],
    )
)