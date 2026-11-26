from dataclasses import field

import flet as ft
import monsterData as mData
import itemData as iData
import locations.shop as shop

playerData = {
    "name": None,
    "armor": None,
    "weapon": None,
    "health": 100,
    "currentloc": "village",
    "gold": 100,
    "class": None,
}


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


    def char_ButtonClicked(e: ft.Event[ft.Button]):
        button = e.control.content
        isClass = True if button in classes else False
        isWeapon = True if button in weapons else False
        isArmor = True if button in armor else False
        
        match True:
            case isClass:
                playerData["class"] = e.control.content
                if classB.content != e.control.content:
                    classB.bgcolor = "#c79904"
                e.control.bgcolor = "#fcfcfc"

            case isWeapon:
                playerData["weapon"] = e.control.content
                if weaponB.content != e.control.content:
                    weaponB.bgcolor = "#8c0422"
                e.control.bgcolor = "#fcfcfc"
            case isArmor:
                playerData["armor"] = e.control.content
                if armorB.content != e.control.content:
                    armorB.bgcolor = "#012f78"
                e.control.bgcolor = "#fcfcfc"




    classButtons = ft.Column(
        expand=True,
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.ListView(
                spacing=10,
                controls=[
                    classB := ft.Button(
                        bgcolor="#c79904",
                        content=classes[x],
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
            ft.ListView(
                spacing=10,
                controls=[
                    weaponB := ft.Button(
                        bgcolor="#8c0422",
                        content=weapons[x],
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
            ft.ListView(
                spacing=10,
                controls=[
                    armorB := ft.Button(
                        bgcolor="#012f78",
                        content=armor[x],
                        data="0",
                        on_click=char_ButtonClicked,
                    )
                    for x in range(len(armor))
                ],
            )
        ],
    )

    def startGame_buttonClicked(e: ft.Event[ft.Button]):
        mainmenu.visible = False
        charCreate.visible = True

    def charName_buttonClicked(e: ft.Event[ft.Button]):
        if (
            playerData["name"] == None
            or playerData["armor"] == None
            or playerData["class"] == None
            or playerData["weapon"] == None
        ):
            pass
        else:
            playerData["name"] = charName.value
            charCreate.visible = False


    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Container(
                bgcolor="#121212",
                content=ft.Column(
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
                        ft.Container(expand=True, visible=False),
                    ],
                ),
            ),
        )
    )


if __name__ == "__main__":
    ft.run(main, assets_dir="assets")
