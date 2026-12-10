from dataclasses import field

import flet as ft
import monsterData as mData
import itemData as iData
import locations.shop as shop
import locations.village as village
import locations.path as path
import locations.forest as forest

playerData = {
    "name": None,
    "armor": None,
    "weapon": None,
    "maxhealth": 100,
    "health": 100,
    "currentloc": "village",
    "gold": 100,
    "class": None,
}
playerInventory = []

classes = [x for x in iData.classData]
weapons = [x for x in iData.weaponData]
armor = [x for x in iData.armorData]
forestMonsters = [x for x in mData.forestMonsterData]
caveMonsters = []


@ft.control
class itemCoicebox(ft.Container):
    width: int = 300
    height: int = 300
    bgcolor: str = "#1E1E1E"
    border: ft.Border = field(default_factory=lambda: ft.Border.all(1, "#6d638f"))


@ft.control
class charCreateTitle(ft.Row):
    alignment: ft.MainAxisAlignment = ft.MainAxisAlignment.CENTER


def main(page: ft.Page):
    page.title = "Adventure App"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.START

    selected_button_color = "#09a706"
    button_groups = []

    def char_ButtonClicked(e: ft.Event[ft.Button]):
        selected_button = e.control
        for buttons, original_color, player_data_key in button_groups:
            if selected_button not in buttons.controls:
                continue

            is_selecting = selected_button.bgcolor != selected_button_color
            for button in buttons.controls:
                button.bgcolor = original_color

            if is_selecting:
                selected_button.bgcolor = selected_button_color
                if " Armor" in selected_button.content:
                    playerData[player_data_key] = selected_button.content.replace(
                        " Armor", ""
                    ).lower()
                else:
                    playerData[player_data_key] = selected_button.content.lower()
            else:
                playerData[player_data_key] = None

            page.update()
            return

    classButtons = ft.Column(
        expand=True,
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            Cbuttons := ft.ListView(
                spacing=10,
                controls=[
                    ft.Button(
                        bgcolor="#c79904",
                        content=classes[x].title(),
                        data="0",
                        on_click=char_ButtonClicked,
                    )
                    for x in range(len(classes))
                ],
            )
        ],
    )

    weaponButtons = ft.Column(
        expand=True,
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            Wbuttons := ft.ListView(
                spacing=10,
                controls=[
                    ft.Button(
                        bgcolor="#8c0422",
                        content=weapons[x].title(),
                        data="0",
                        on_click=char_ButtonClicked,
                    )
                    for x in range(len(weapons))
                ],
            )
        ],
    )

    armorButtons = ft.Column(
        expand=True,
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            Abuttons := ft.ListView(
                spacing=10,
                controls=[
                    ft.Button(
                        bgcolor="#012f78",
                        content=armor[x].title() + " Armor",
                        data="0",
                        on_click=char_ButtonClicked,
                    )
                    for x in range(len(armor))
                ],
            )
        ],
    )

    button_groups.extend(
        [
            (Cbuttons, "#c79904", "class"),
            (Wbuttons, "#8c0422", "weapon"),
            (Abuttons, "#012f78", "armor"),
        ]
    )

    playerInvList = ft.ListView(
        spacing=10, controls=[ft.Button(content=x) for x in playerInventory]
    )

    playerInv = ft.Column(
        visible=False,
        alignment=ft.MainAxisAlignment.START,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        width=200,
        controls=[
            ft.Text(value="Inventory", size=24),
            ft.Text(
                value="HP: "
                + str(playerData["maxhealth"]) + "/" + str(playerData["health"]),
                size=20, color="#E10000"
            ),
            ft.Text(value="Gold: " + str(playerData["gold"]), color="#FFF700", size=20),
            ft.Divider(),
            playerInvList,
        ],
    )

    def InvUpdate():
        y = 0
        for ft.Button in playerInvList.controls:
            playerInvList.controls.remove[y]
            y += 1
        for x in range(len(playerInventory)):
            playerInvList.controls.append(ft.Button(content=playerInventory[x]))

    def startGame_buttonClicked(e: ft.Event[ft.Button]):
        mainmenu.visible = False
        charCreate.visible = True

    def charName_buttonClicked(e: ft.Event[ft.Button]):
        if (
            charName.value == None
            or playerData["armor"] == None
            or playerData["class"] == None
            or playerData["weapon"] == None
        ):
            pass
        else:
            playerData["name"] = charName.value
            playerData["maxhealth"] = iData.classData[playerData["class"]]["health"]
            playerData["health"] = playerData["maxhealth"]
            charCreate.visible = False
            playerInventory.append(playerData["armor"].title() + " Armor")
            playerInventory.append(playerData["weapon"].title())
            InvUpdate()
            playerInv.visible = True
            village.village.visible = True

    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Container(
                bgcolor="#121212",
                content=ft.Row(
                    controls=[
                        ft.Container(
                            border=ft.Border.only(right=ft.BorderSide(4, "#E3E3E3")),
                            content=playerInv,
                        ),
                        ft.Column(
                            expand=True,
                            alignment=ft.MainAxisAlignment.START,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                mainmenu := ft.Container(
                                    expand=True,
                                    content=ft.Column(
                                        expand=True,
                                        alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Row(
                                                expand=True,
                                                controls=[
                                                    ft.Image(
                                                        expand=True,
                                                        src="Forest.png",
                                                        fit=ft.BoxFit.FILL,
                                                    ),
                                                ],
                                            ),
                                            ft.Divider(),
                                            ft.Row(
                                                expand=True,
                                                alignment=ft.MainAxisAlignment.CENTER,
                                                controls=[
                                                    ft.Button(
                                                        content="Start",
                                                        on_click=startGame_buttonClicked,
                                                    ),
                                                ],
                                            ),
                                        ],
                                    ),
                                ),
                                charCreate := ft.Container(
                                    expand=True,
                                    visible=False,
                                    content=ft.Column(
                                        expand=True,
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            ft.Text("Character Creator", size=24),
                                            charName := ft.TextField(
                                                value=None,
                                                label="Name",
                                                hint_text="Enter your adventurers name",
                                            ),
                                            ft.Container(
                                                ft.Row(
                                                    expand=True,
                                                    alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                                                    controls=[
                                                        itemCoicebox(
                                                            content=ft.Column(
                                                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                                                spacing=2,
                                                                controls=[
                                                                    ft.Container(
                                                                        bgcolor="#9a9a9a",
                                                                        content=charCreateTitle(
                                                                            controls=[
                                                                                ft.Text(
                                                                                    "Classes",
                                                                                    size=20,
                                                                                ),
                                                                            ],
                                                                        ),
                                                                    ),
                                                                    ft.Divider(
                                                                        height=0,
                                                                        thickness=4,
                                                                        color="#6d638f",
                                                                    ),
                                                                    classButtons,
                                                                ],
                                                            ),
                                                        ),
                                                        itemCoicebox(
                                                            content=ft.Column(
                                                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                                                spacing=2,
                                                                controls=[
                                                                    ft.Container(
                                                                        bgcolor="#9a9a9a",
                                                                        content=charCreateTitle(
                                                                            controls=[
                                                                                ft.Text(
                                                                                    "Title2",
                                                                                    size=20,
                                                                                ),
                                                                            ],
                                                                        ),
                                                                    ),
                                                                    ft.Divider(
                                                                        height=0,
                                                                        thickness=4,
                                                                        color="#6d638f",
                                                                    ),
                                                                    weaponButtons,
                                                                ],
                                                            ),
                                                        ),
                                                        itemCoicebox(
                                                            content=ft.Column(
                                                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                                                spacing=2,
                                                                controls=[
                                                                    ft.Container(
                                                                        bgcolor="#9a9a9a",
                                                                        content=charCreateTitle(
                                                                            controls=[
                                                                                ft.Text(
                                                                                    "Title3",
                                                                                    size=20,
                                                                                ),
                                                                            ],
                                                                        ),
                                                                    ),
                                                                    ft.Divider(
                                                                        height=0,
                                                                        thickness=4,
                                                                        color="#6d638f",
                                                                    ),
                                                                    armorButtons,
                                                                ],
                                                            ),
                                                        ),
                                                    ],
                                                ),
                                            ),
                                            ft.Button(
                                                content="Finalize",
                                                on_click=charName_buttonClicked,
                                            ),
                                        ],
                                    ),
                                ),
                                village.village,
                                shop.shop,
                            ],
                        ),
                    ]
                ),
            ),
        )
    )


if __name__ == "__main__":
    ft.run(main, assets_dir="assets")
