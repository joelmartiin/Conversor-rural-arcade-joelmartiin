@namespace
class SpriteKind:
    Arbol = SpriteKind.create()
    talado = SpriteKind.create()
    Casa = SpriteKind.create()
    NPC = SpriteKind.create()
def abrir_menu():
    global menu_abierto, opcion, msg_menu, menu_sprite
    menu_abierto = True
    opcion = 0
    msg_menu = ""
    menu_sprite = sprites.create(image.create(140, 108), SpriteKind.food)
    menu_sprite.set_flag(SpriteFlag.RELATIVE_TO_CAMERA, True)
    menu_sprite.set_flag(SpriteFlag.GHOST, True)
    menu_sprite.set_position(80, 60)
    menu_sprite.z = 200
    dibujar_menu()

def on_down_pressed():
    global opcion, msg_menu
    if menu_abierto:
        if opcion < 4:
            opcion += 1
        else:
            opcion = 0
        msg_menu = ""
        dibujar_menu()
    elif empezando and not (inv_abierto):
        animation.run_image_animation(pj1,
            [img("""
                    . . . . . . f f f f . . . . . .
                    . . . . f f f 2 2 f f f . . . .
                    . . . f f f 2 2 2 2 f f f . . .
                    . . f f f e e e e e e f f f . .
                    . . f f e 2 2 2 2 2 2 e e f . .
                    . . f e 2 f f f f f f 2 e f . .
                    . . f f f f e e e e f f f f . .
                    . f f e f b f 4 4 f b f e f f .
                    . f e e 4 1 f d d f 1 4 e e f .
                    . . f e e d d d d d d e e f . .
                    . . . f e e 4 4 4 4 e e f . . .
                    . . e 4 f 2 2 2 2 2 2 f 4 e . .
                    . . 4 d f 2 2 2 2 2 2 f d 4 . .
                    . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
                    . . . . . f f f f f f . . . . .
                    . . . . . f f . . f f . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . f f f f . . . . . .
                    . . . . f f f 2 2 f f f . . . .
                    . . . f f f 2 2 2 2 f f f . . .
                    . . f f f e e e e e e f f f . .
                    . . f f e 2 2 2 2 2 2 e e f . .
                    . f f e 2 f f f f f f 2 e f f .
                    . f f f f f e e e e f f f f f .
                    . . f e f b f 4 4 f b f e f . .
                    . . f e 4 1 f d d f 1 4 e f . .
                    . . . f e 4 d d d d 4 e f e . .
                    . . f e f 2 2 2 2 e d d 4 e . .
                    . . e 4 f 2 2 2 2 e d d e . . .
                    . . . . f 4 4 5 5 f e e . . . .
                    . . . . f f f f f f f . . . . .
                    . . . . f f f . . . . . . . . .
                    """),
                img("""
                    . . . . . . f f f f . . . . . .
                    . . . . f f f 2 2 f f f . . . .
                    . . . f f f 2 2 2 2 f f f . . .
                    . . f f f e e e e e e f f f . .
                    . . f f e 2 2 2 2 2 2 e e f . .
                    . . f e 2 f f f f f f 2 e f . .
                    . . f f f f e e e e f f f f . .
                    . f f e f b f 4 4 f b f e f f .
                    . f e e 4 1 f d d f 1 4 e e f .
                    . . f e e d d d d d d e e f . .
                    . . . f e e 4 4 4 4 e e f . . .
                    . . e 4 f 2 2 2 2 2 2 f 4 e . .
                    . . 4 d f 2 2 2 2 2 2 f d 4 . .
                    . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
                    . . . . . f f f f f f . . . . .
                    . . . . . f f . . f f . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . f f f f . . . . . .
                    . . . . f f f 2 2 f f f . . . .
                    . . . f f f 2 2 2 2 f f f . . .
                    . . f f f e e e e e e f f f . .
                    . . f e e 2 2 2 2 2 2 e f f . .
                    . f f e 2 f f f f f f 2 e f f .
                    . f f f f f e e e e f f f f f .
                    . . f e f b f 4 4 f b f e f . .
                    . . f e 4 1 f d d f 1 4 e f . .
                    . . e f e 4 d d d d 4 e f . . .
                    . . e 4 d d e 2 2 2 2 f e f . .
                    . . . e d d e 2 2 2 2 f 4 e . .
                    . . . . e e f 5 5 4 4 f . . . .
                    . . . . . f f f f f f f . . . .
                    . . . . . . . . . f f f . . . .
                    """)],
            100,
            True)
controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_pressed)

def abrir_inventario():
    global inv_abierto, panel, inv_sprite
    inv_abierto = True
    panel = image.create(120, 84)
    panel.fill(15)
    panel.draw_rect(0, 0, 120, 84, 1)
    panel.print("INVENTARIO", 24, 5, 5)
    panel.print("Madera:   " + ("" + ("" + ("" + ("" + str(madera))))),
        10,
        18,
        1)
    panel.print("Gallinas: " + ("" + ("" + ("" + ("" + str(gallinas))))),
        10,
        28,
        1)
    panel.print("Patatas:  " + ("" + ("" + ("" + str(Math.idiv(patatas, 10))))) + "." + ("" + ("" + ("" + str(patatas % 10)))) + " kg",
        10,
        38,
        1)
    panel.print("Cabras:   " + ("" + ("" + ("" + ("" + str(cabras))))),
        10,
        48,
        1)
    panel.print("Huevos:   " + ("" + ("" + ("" + ("" + str(huevos))))),
        10,
        58,
        1)
    panel.print("Caballos: " + ("" + ("" + ("" + ("" + str(caballos))))),
        10,
        68,
        1)
    inv_sprite = sprites.create(panel, SpriteKind.food)
    inv_sprite.set_flag(SpriteFlag.RELATIVE_TO_CAMERA, True)
    inv_sprite.set_flag(SpriteFlag.GHOST, True)
    inv_sprite.set_position(80, 60)
    inv_sprite.z = 10

def on_on_overlap(sprite2, otherSprite2):
    global dentro, contadorarboles, Vendedor
    pj1.say_text("Pulsa A", 100)
    if controller.A.is_pressed() and not (dentro):
        dentro = True
        # quitar los árboles y esconder la casa
        sprites.destroy_all_sprites_of_kind(SpriteKind.Arbol)
        contadorarboles = 4
        Casa2.set_flag(SpriteFlag.INVISIBLE, True)
        Casa2.set_flag(SpriteFlag.GHOST, True)
        # cambiar de mapa y colocar al jugador
        tiles.set_current_tilemap(tilemap("""
            casa
            """))
        tiles.place_on_tile(pj1, tiles.get_tile_location(5, 5))
        Vendedor = sprites.create(img("""
                . f f f . f f f f . f f f .
                f f f f f c c c c f f f f f
                f f f f b c c c c b f f f f
                f f f c 3 c c c c 3 c f f f
                . f 3 3 c c c c c c 3 3 f .
                . f c c c c 4 4 c c c c f .
                . f f c c 4 4 4 4 c c f f .
                . f f f b f 4 4 f b f f f .
                . f f 4 1 f d d f 1 4 f f .
                . . f f d d d d d d f f . .
                . . e f e 4 4 4 4 e f e . .
                . e 4 f b 3 3 3 3 b f 4 e .
                . 4 d f 3 3 3 3 3 3 c d 4 .
                . 4 4 f 6 6 6 6 6 6 f 4 4 .
                . . . . f f f f f f . . . .
                . . . . f f . . f f . . . .
                """),
            SpriteKind.NPC)
        tiles.place_on_tile(Vendedor, tiles.get_tile_location(3, 2))
sprites.on_overlap(SpriteKind.player, SpriteKind.Casa, on_on_overlap)

def on_right_pressed():
    animation.run_image_animation(pj1,
        [img("""
                . . . . . . f f f f f f . . . .
                . . . . f f e e e e f 2 f . . .
                . . . f f e e e e f 2 2 2 f . .
                . . . f e e e f f e e e e f . .
                . . . f f f f e e 2 2 2 2 e f .
                . . . f e 2 2 2 f f f f e 2 f .
                . . f f f f f f f e e e f f f .
                . . f f e 4 4 e b f 4 4 e e f .
                . . f e e 4 d 4 1 f d d e f . .
                . . . f e e e 4 d d d d f . . .
                . . . . f f e e 4 4 4 e f . . .
                . . . . . 4 d d e 2 2 2 f . . .
                . . . . . e d d e 2 2 2 f . . .
                . . . . . f e e f 4 5 5 f . . .
                . . . . . . f f f f f f . . . .
                . . . . . . . f f f . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f f f . . . .
                . . . . f f e e e e f 2 f . . .
                . . . f f e e e e f 2 2 2 f . .
                . . . f e e e f f e e e e f . .
                . . . f f f f e e 2 2 2 2 e f .
                . . . f e 2 2 2 f f f f e 2 f .
                . . f f f f f f f e e e f f f .
                . . f f e 4 4 e b f 4 4 e e f .
                . . f e e 4 d 4 1 f d d e f . .
                . . . f e e e e e d d d f . . .
                . . . . . f 4 d d e 4 e f . . .
                . . . . . f e d d e 2 2 f . . .
                . . . . f f f e e f 5 5 f f . .
                . . . . f f f f f f f f f f . .
                . . . . . f f . . . f f f . . .
                """),
            img("""
                . . . . . . f f f f f f . . . .
                . . . . f f e e e e f 2 f . . .
                . . . f f e e e e f 2 2 2 f . .
                . . . f e e e f f e e e e f . .
                . . . f f f f e e 2 2 2 2 e f .
                . . . f e 2 2 2 f f f f e 2 f .
                . . f f f f f f f e e e f f f .
                . . f f e 4 4 e b f 4 4 e e f .
                . . f e e 4 d 4 1 f d d e f . .
                . . . f e e e 4 d d d d f . . .
                . . . . f f e e 4 4 4 e f . . .
                . . . . . 4 d d e 2 2 2 f . . .
                . . . . . e d d e 2 2 2 f . . .
                . . . . . f e e f 4 5 5 f . . .
                . . . . . . f f f f f f . . . .
                . . . . . . . f f f . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f f f . . . .
                . . . . f f e e e e f 2 f . . .
                . . . f f e e e e f 2 2 2 f . .
                . . . f e e e f f e e e e f . .
                . . . f f f f e e 2 2 2 2 e f .
                . . . f e 2 2 2 f f f f e 2 f .
                . . f f f f f f f e e e f f f .
                . . f f e 4 4 e b f 4 4 e e f .
                . . f e e 4 d 4 1 f d d e f . .
                . . . f e e e 4 d d d d f . . .
                . . . . 4 d d e 4 4 4 e f . . .
                . . . . e d d e 2 2 2 2 f . . .
                . . . . f e e f 4 4 5 5 f f . .
                . . . . f f f f f f f f f f . .
                . . . . . f f . . . f f f . . .
                """)],
        100,
        True)
controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed)

def on_left_pressed():
    animation.run_image_animation(pj1,
        [img("""
                . . . . f f f f f f . . . . . .
                . . . f 2 f e e e e f f . . . .
                . . f 2 2 2 f e e e e f f . . .
                . . f e e e e f f e e e f . . .
                . f e 2 2 2 2 e e f f f f . . .
                . f 2 e f f f f 2 2 2 e f . . .
                . f f f e e e f f f f f f f . .
                . f e e 4 4 f b e 4 4 e f f . .
                . . f e d d f 1 4 d 4 e e f . .
                . . . f d d d d 4 e e e f . . .
                . . . f e 4 4 4 e e f f . . . .
                . . . f 2 2 2 e d d 4 . . . . .
                . . . f 2 2 2 e d d e . . . . .
                . . . f 5 5 4 f e e f . . . . .
                . . . . f f f f f f . . . . . .
                . . . . . . f f f . . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . f f f f f f . . . . . .
                . . . f 2 f e e e e f f . . . .
                . . f 2 2 2 f e e e e f f . . .
                . . f e e e e f f e e e f . . .
                . f e 2 2 2 2 e e f f f f . . .
                . f 2 e f f f f 2 2 2 e f . . .
                . f f f e e e f f f f f f f . .
                . f e e 4 4 f b e 4 4 e f f . .
                . . f e d d f 1 4 d 4 e e f . .
                . . . f d d d e e e e e f . . .
                . . . f e 4 e d d 4 f . . . . .
                . . . f 2 2 e d d e f . . . . .
                . . f f 5 5 f e e f f f . . . .
                . . f f f f f f f f f f . . . .
                . . . f f f . . . f f . . . . .
                """),
            img("""
                . . . . f f f f f f . . . . . .
                . . . f 2 f e e e e f f . . . .
                . . f 2 2 2 f e e e e f f . . .
                . . f e e e e f f e e e f . . .
                . f e 2 2 2 2 e e f f f f . . .
                . f 2 e f f f f 2 2 2 e f . . .
                . f f f e e e f f f f f f f . .
                . f e e 4 4 f b e 4 4 e f f . .
                . . f e d d f 1 4 d 4 e e f . .
                . . . f d d d d 4 e e e f . . .
                . . . f e 4 4 4 e e f f . . . .
                . . . f 2 2 2 e d d 4 . . . . .
                . . . f 2 2 2 e d d e . . . . .
                . . . f 5 5 4 f e e f . . . . .
                . . . . f f f f f f . . . . . .
                . . . . . . f f f . . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . f f f f f f . . . . . .
                . . . f 2 f e e e e f f . . . .
                . . f 2 2 2 f e e e e f f . . .
                . . f e e e e f f e e e f . . .
                . f e 2 2 2 2 e e f f f f . . .
                . f 2 e f f f f 2 2 2 e f . . .
                . f f f e e e f f f f f f f . .
                . f e e 4 4 f b e 4 4 e f f . .
                . . f e d d f 1 4 d 4 e e f . .
                . . . f d d d d 4 e e e f . . .
                . . . f e 4 4 4 e d d 4 . . . .
                . . . f 2 2 2 2 e d d e . . . .
                . . f f 5 5 4 4 f e e f . . . .
                . . f f f f f f f f f f . . . .
                . . . f f f . . . f f . . . . .
                """)],
        100,
        True)
controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed)

def on_a_pressed():
    if menu_abierto:
        comprar()
    elif empezando and not (inv_abierto):
        actualizar_cerca()
        if dentro and cerca:
            abrir_menu()
        else:
            animation.run_image_animation(pj1,
                [img("""
                        . . . . . . . . . . . . . . . .
                        . . . . . f f f f f f . . . . .
                        . . . . f 2 f e e e e f f . . .
                        . . . f 2 2 2 f e e e e f f . .
                        . . . f e e e e f f e e e f . .
                        . . f e 2 2 2 2 e e f f f f . .
                        . . f 2 e f f f f 2 2 2 e f . .
                        . . f f f e e e f f f f f f f .
                        . . f e e 4 4 f b e 4 4 e f f .
                        . . f f e d d f 1 4 d 4 e e f .
                        . f d d f d d d d 4 e e e f . .
                        . f b b f e e e 4 e e f . . . .
                        . f b b e d d 4 2 2 2 f . . . .
                        . . f b e d d e 4 4 4 f f . . .
                        . . . f f e e f f f f f f . . .
                        . . . . f f f . . . f f . . . .
                        """),
                    img("""
                        . . . . . . . . . . . . . . . .
                        . . . . . f f f f f f . . . . .
                        . . . . f 2 f e e e e f f . . .
                        . . . f 2 2 2 f e e e e f f . .
                        . . . f e e e e f f e e e f . .
                        . . f e 2 2 2 2 e e f f f f . .
                        . . f 2 e f f f f 2 2 2 e f . .
                        . . f f f e e e f f f f f f f .
                        . . f e e 4 4 f b e 4 4 e f f .
                        . . . f e d d f 1 4 d 4 e e f .
                        . . . . f d d d e e e e e f . .
                        . . . . f e 4 e d d 4 f . . . .
                        . . . . f 2 2 e d d e f . . . .
                        . . . f f 5 5 f e e f f f . . .
                        . . . f f f f f f f f f f . . .
                        . . . . f f f . . . f f . . . .
                        """),
                    img("""
                        . . . . . f f f f f f . . . . .
                        . . . . f 2 f e e e e f f . . .
                        . . . f 2 2 2 f e e e e f f . .
                        . . . f e e e e f f e e e f . .
                        . . f e 2 2 2 2 e e f f f f . .
                        . . f 2 e f f f f 2 2 2 e f . .
                        . . f f f e e e f f f f f f f .
                        . . f e e 4 4 f b e 4 4 e f f .
                        . . f f e d d f 1 4 d 4 e e f .
                        . f d d f d d d d 4 e e e f . .
                        . f b b f e e e 4 e e f f . . .
                        . f b b e d d 4 2 2 2 f . . . .
                        . . f b e d d e 2 2 2 e . . . .
                        . . . f f e e f 4 4 4 f . . . .
                        . . . . . f f f f f f . . . . .
                        . . . . . . . f f f . . . . . .
                        """),
                    img("""
                        . . . . . . . . . . . . . . . .
                        . . . . f f f f f f . . . . . .
                        . . . f 2 f e e e e f f . . . .
                        . . f 2 2 2 f e e e e f f . . .
                        . . f e e e e f f e e e f . . .
                        . f e 2 2 2 2 e e f f f f . . .
                        . f 2 e f f f f 2 2 2 e f . . .
                        . f f f e e e f f f f f f f . .
                        . f e e 4 4 f b e 4 4 e f f . .
                        . . f e d d f 1 4 d 4 e e f . .
                        . . . f d d d e e e e e f . . .
                        . . . f e 4 e d d 4 f . . . . .
                        . . . f 2 2 e d d e f . . . . .
                        . . f f 5 5 f e e f f f . . . .
                        . . f f f f f f f f f f . . . .
                        . . . f f f . . . f f . . . . .
                        """)],
                100,
                True)
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_b_pressed():
    if empezando:
        if menu_abierto:
            cerrar_menu()
        elif inv_abierto:
            cerrar_inventario()
        else:
            abrir_inventario()
controller.B.on_event(ControllerButtonEvent.PRESSED, on_b_pressed)

def on_on_overlap2(sprite, otherSprite):
    global contadorarboles, madera
    if controller.A.is_pressed() and not (inv_abierto):
        otherSprite.set_kind(SpriteKind.talado)
        contadorarboles += 0 - 1
        sprites.destroy(otherSprite, effects.spray, 500)
        madera += 1
sprites.on_overlap(SpriteKind.player, SpriteKind.Arbol, on_on_overlap2)

def comprar():
    global madera, gallinas, patatas, cabras, huevos, caballos, msg_menu
    if madera >= precios[opcion]:
        madera += 0 - precios[opcion]
        if opcion == 0:
            gallinas += 1
        elif opcion == 1:
            patatas += 15
        elif opcion == 2:
            cabras += 1
        elif opcion == 3:
            huevos += 12
        else:
            caballos += 1
        msg_menu = "Comprado!"
        music.ba_ding.play()
    else:
        msg_menu = "Te falta madera"
        music.thump.play()
    dibujar_menu()
def salir_casa():
    global dentro, contadorarboles
    dentro = False
    contadorarboles = 0
    tiles.set_current_tilemap(tilemap("""
        Dia
        """))
    Casa2.set_flag(SpriteFlag.INVISIBLE, False)
    Casa2.set_flag(SpriteFlag.GHOST, False)
    pj1.set_position(296, 130)
    sprites.destroy_all_sprites_of_kind(SpriteKind.NPC)

def on_up_pressed():
    global opcion, msg_menu
    if menu_abierto:
        if opcion > 0:
            opcion -= 1
        else:
            opcion = 4
        msg_menu = ""
        dibujar_menu()
    elif empezando and not (inv_abierto):
        animation.run_image_animation(pj1,
            [img("""
                    . . . . . . f f f f . . . . . .
                    . . . . f f e e e e f f . . . .
                    . . . f e e e f f e e e f . . .
                    . . f f f f f 2 2 f f f f f . .
                    . . f f e 2 e 2 2 e 2 e f f . .
                    . . f e 2 f 2 f f 2 f 2 e f . .
                    . . f f f 2 2 e e 2 2 f f f . .
                    . f f e f 2 f e e f 2 f e f f .
                    . f e e f f e e e e f e e e f .
                    . . f e e e e e e e e e e f . .
                    . . . f e e e e e e e e f . . .
                    . . e 4 f f f f f f f f 4 e . .
                    . . 4 d f 2 2 2 2 2 2 f d 4 . .
                    . . 4 4 f 4 4 4 4 4 4 f 4 4 . .
                    . . . . . f f f f f f . . . . .
                    . . . . . f f . . f f . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . f f f f . . . . . .
                    . . . . f f e e e e f f . . . .
                    . . . f e e e f f e e e f . . .
                    . . . f f f f 2 2 f f f f . . .
                    . . f f e 2 e 2 2 e 2 e f f . .
                    . . f e 2 f 2 f f f 2 f e f . .
                    . . f f f 2 f e e 2 2 f f f . .
                    . . f e 2 f f e e 2 f e e f . .
                    . f f e f f e e e f e e e f f .
                    . f f e e e e e e e e e e f f .
                    . . . f e e e e e e e e f . . .
                    . . . e f f f f f f f f 4 e . .
                    . . . 4 f 2 2 2 2 2 e d d 4 . .
                    . . . e f f f f f f e e 4 . . .
                    . . . . f f f . . . . . . . . .
                    """),
                img("""
                    . . . . . . f f f f . . . . . .
                    . . . . f f e e e e f f . . . .
                    . . . f e e e f f e e e f . . .
                    . . f f f f f 2 2 f f f f f . .
                    . . f f e 2 e 2 2 e 2 e f f . .
                    . . f e 2 f 2 f f 2 f 2 e f . .
                    . . f f f 2 2 e e 2 2 f f f . .
                    . f f e f 2 f e e f 2 f e f f .
                    . f e e f f e e e e f e e e f .
                    . . f e e e e e e e e e e f . .
                    . . . f e e e e e e e e f . . .
                    . . e 4 f f f f f f f f 4 e . .
                    . . 4 d f 2 2 2 2 2 2 f d 4 . .
                    . . 4 4 f 4 4 4 4 4 4 f 4 4 . .
                    . . . . . f f f f f f . . . . .
                    . . . . . f f . . f f . . . . .
                    """),
                img("""
                    . . . . . . . . . . . . . . . .
                    . . . . . . f f f f . . . . . .
                    . . . . f f e e e e f f . . . .
                    . . . f e e e f f e e e f . . .
                    . . . f f f f 2 2 f f f f . . .
                    . . f f e 2 e 2 2 e 2 e f f . .
                    . . f e f 2 f f f 2 f 2 e f . .
                    . . f f f 2 2 e e f 2 f f f . .
                    . . f e e f 2 e e f f 2 e f . .
                    . f f e e e f e e e f f e f f .
                    . f f e e e e e e e e e e f f .
                    . . . f e e e e e e e e f . . .
                    . . e 4 f f f f f f f f e . . .
                    . . 4 d d e 2 2 2 2 2 f 4 . . .
                    . . . 4 e e f f f f f f e . . .
                    . . . . . . . . . f f f . . . .
                    """)],
            100,
            True)
controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed)

def actualizar_cerca():
    global cerca
    cerca = False
    for v in sprites.all_of_kind(SpriteKind.NPC):
        if abs(pj1.x - v.x) < 24 and abs(pj1.y - v.y) < 24:
            cerca = True
def dibujar_menu():
    global panel
    panel = image.create(140, 108)
    panel.fill(15)
    panel.draw_rect(0, 0, 140, 108, 1)
    panel.print("TRUEQUE", 48, 4, 5)
    panel.print("Madera: " + ("" + ("" + str(madera))), 10, 15, 1)
    for j in range(5):
        y = 28 + j * 10
        if j == opcion:
            panel.print(">", 4, y, 5)
        panel.print(nombres[j] + " " + ("" + ("" + str(precios[j]))) + " mad.",
            12,
            y,
            1)
    panel.print(msg_menu, 10, 80, 7)
    panel.print("A:comprar B:salir", 10, 94, 9)
    menu_sprite.set_image(panel)
def cerrar_menu():
    global menu_abierto
    menu_abierto = False
    sprites.destroy(menu_sprite)
def cerrar_inventario():
    global inv_abierto
    inv_abierto = False
    sprites.destroy(inv_sprite)

def on_up_menu():
    global opcion, msg_menu
    if menu_abierto:
        if opcion > 0:
            opcion -= 1
        else:
            opcion = 4
        msg_menu = ""
        dibujar_menu()
controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_menu)

def on_down_menu():
    global opcion, msg_menu
    if menu_abierto:
        if opcion < 4:
            opcion += 1
        else:
            opcion = 0
        msg_menu = ""
        dibujar_menu()
controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_menu)

def on_a_menu():
    if empezando and dentro and not inv_abierto:
        if menu_abierto:
            comprar()
        else:
            actualizar_cerca()
            if cerca:
                abrir_menu()
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_menu)

parado = False
cerca = False
Vendedor: Sprite = None
contadorarboles = 0
dentro = False
inv_sprite: Sprite = None
inv_abierto = False
menu_sprite: Sprite = None
opcion = 0
menu_abierto = False
empezando = False
Casa2: Sprite = None
pj1: Sprite = None
precios: List[number] = []
panel: Image = None
caballos = 0
huevos = 0
cabras = 0
patatas = 0
gallinas = 0
madera = 0
msg_menu = ""
arbol: Sprite = None
nombres = ["Gallina", "Patata 1.5kg", "Cabra", "12 Huevos", "Caballo"]
precios = [6, 2, 6, 3, 12]
tiles.set_current_tilemap(tilemap("""
    Dia
    """))
pj1 = sprites.create(img("""
        . . . . . . f f f f . . . . . .
        . . . . f f f 2 2 f f f . . . .
        . . . f f f 2 2 2 2 f f f . . .
        . . f f f e e e e e e f f f . .
        . . f f e 2 2 2 2 2 2 e e f . .
        . . f e 2 f f f f f f 2 e f . .
        . . f f f f e e e e f f f f . .
        . f f e f b f 4 4 f b f e f f .
        . f e e 4 1 f d d f 1 4 e e f .
        . . f e e d d d d d d e e f . .
        . . . f e e 4 4 4 4 e e f . . .
        . . e 4 f 2 2 2 2 2 2 f 4 e . .
        . . 4 d f 2 2 2 2 2 2 f d 4 . .
        . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
        . . . . . f f f f f f . . . . .
        . . . . . f f . . f f . . . . .
        """),
    SpriteKind.player)
Casa2 = sprites.create(img("""
        ....................e2e22e2e....................
        .................222eee22e2e222.................
        ..............222e22e2e22eee22e222..............
        ...........e22e22eeee2e22e2eeee22e22e...........
        ........eeee22e22e22e2e22e2e22e22e22eeee........
        .....222e22e22eeee22e2e22e2e22eeee22e22e222.....
        ...22eeee22e22e22e22eee22eee22e22e22e22eeee22...
        4cc22e22e22eeee22e22e2e22e2e22e22eeee22e22e22cc4
        6c6eee22e22e22e22e22e2e22e2e22e22e22e22e22eee6c6
        46622e22eeee22e22eeee2e22e2eeee22e22eeee22e22664
        46622e22e22e22eeee22e2e22e2e22eeee22e22e22e22664
        4cc22eeee22e22e22e22eee22eee22e22e22e22eeee22cc4
        6c622e22e22eeee22e22e2e22e2e22e22eeee22e22e226c6
        466eee22e22e22e22e22e2e22e2e22e22e22e22e22eee664
        46622e22eeee22e22e22e2e22e2e22e22e22eeee22e22664
        4cc22e22e22e22e22eeee2e22e2eeee22e22e22e22e22cc4
        6c622eeee22e22eeee22eee22eee22eeee22e22eeee226c6
        46622e22e22eeee22e22e2e22e2e22e22eeee22e22e22664
        466eee22e22e22e22e22e2e22e2e22e22e22e22e22eee664
        4cc22e22eeee22e22e22e2e22e2e22e22e22eeee22e22cc4
        6c622e22e22e22e22e22eee22eee22e22e22e22e22e226c6
        46622eeee22e22e22eeecc6666cceee22e22e22eeee22664
        46622e22e22e22eeecc6666666666cceee22e22e22e22664
        4cceee22e22eeecc66666cccccc66666cceee22e22eeecc4
        6c622e22eeecc66666cc64444446cc66666cceee22e226c6
        46622e22cc66666cc64444444444446cc66666cc22e22664
        46622cc6666ccc64444444444444444446ccc6666cc22664
        4ccc6666ccc6444bcc666666666666ccb4446ccc6666ccc4
        cccccccc6666666cb44444444444444bc6666666cccccccc
        64444444444446c444444444444444444c64444444444446
        66cb444444444cb411111111111111114bc444444444bc66
        666cccccccccccd166666666666666661dccccccccccc666
        6666444444444c116eeeeeeeeeeeeee611c4444444446666
        666e2222222e4c16e4e44e44e44e44ee61c4e2222222e666
        666eeeeeeeee4c16e4e44e44e44e44ee61c4eeeeeeeee666
        666eddddddde4c66f4e4effffffe44ee66c4eddddddde666
        666edffdffde4c66f4effffffffff4ee66c4edffdffde666
        666edccdccde4c66f4effffffffffeee66c4edccdccde666
        666eddddddde4c66f4eeeeeeeeeeeeee66c4eddddddde666
        c66edffdffde4c66e4e44e44e44e44ee66c4edffdffde66c
        c66edccdccde4c66e4e44e44e44e44ee66c4edccdccde66c
        cc66666666664c66e4e44e44e44feeee66c46666666666cc
        .c66444444444c66e4e44e44e44ffffe66c44444444466c.
        ..c64eee4eee4c66f4e44e44e44f44fe66c4eee4eee46c..
        ...c4eee4eee4c66f4e44e44e44effee66c4eee4eee4c...
        ....644444444c66f4e44e44e44e44ee66c444444446....
        .....64eee444c66f4e44e44e44e44ee66c444eee46.....
        ......6ccc666c66e4e44e44e44e44ee66c666ccc6......
        """),
    SpriteKind.Casa)
pj1.set_position(200, 170)
pj1.z = 2
Casa2.z = 1
Casa2.set_position(296, 90)
scene.camera_follow_sprite(pj1)
game.splash("Bienvenido", "al conversor rural")
game.splash("Recoge madera con A")
game.splash("Luego intercambiala en la", "casa por otros productos")
empezando = True

def on_forever_arboles():
    global arbol, contadorarboles
    while empezando and contadorarboles < 3:
        arbol = sprites.create(img("""
                ........................
                ...........66...........
                ..........6776..........
                ..........6776..........
                .........877778.........
                ........86777768........
                .......6777777776.......
                ......677677776776......
                ......866777777668......
                .....86677677677668.....
                ....8668866766888668....
                ....8888668886686888....
                .....86868868868668.....
                ....866888668888868.....
                ....8688886888888888....
                ....8886688888866888....
                ....8676888868886768....
                ...87778868678688776....
                ..8777767767787767778...
                .877767777777677776778..
                .8866777777777777776778.
                .8667776776767776777688.
                ..887766768668776667668.
                ..8688668886688686688668
                .86688688686866888688888
                8668868866888866888868..
                88886686688888868688668.
                .8688888888888888668868.
                .8878888868868878868788.
                .87768776788778777667788
                877677767787776767776778
                88877787766777777877788.
                ..88886786777667768888..
                .....86887786668868.....
                ......8886888668888.....
                .........88ee88.........
                .........feeeef.........
                .........feeeef.........
                ........feeefeef........
                ........fefeffef........
                """),
            SpriteKind.Arbol)
        tiles.place_on_tile(arbol,
            tiles.get_tile_location(randint(1, 10), randint(1, 20)))
        arbol.z = 3
        contadorarboles += 1
    pause(100)
forever(on_forever_arboles)

def on_forever():
    if empezando and dentro and not (menu_abierto) and not (inv_abierto):
        for w in sprites.all_of_kind(SpriteKind.NPC):
            if abs(pj1.x - w.x) < 24 and abs(pj1.y - w.y) < 24:
                w.say_text("Pulsa A", 100)
    pause(50)
forever(on_forever)

def on_forever2():
    global parado
    if empezando:
        if inv_abierto or menu_abierto:
            pj1.set_velocity(0, 0)
        elif controller.right.is_pressed():
            parado = False
            pj1.set_velocity(100, 0)
        elif controller.left.is_pressed():
            parado = False
            pj1.set_velocity(-100, 0)
        elif controller.up.is_pressed():
            parado = False
            pj1.set_velocity(0, -100)
        elif controller.down.is_pressed():
            parado = False
            pj1.set_velocity(0, 100)
        elif controller.A.is_pressed():
            parado = False
            pj1.set_velocity(0, 0)
        else:
            pj1.set_velocity(0, 0)
            if not (parado):
                parado = True
                animation.run_image_animation(pj1,
                    [img("""
                        . . . . . . f f f f . . . . . .
                        . . . . f f f 2 2 f f f . . . .
                        . . . f f f 2 2 2 2 f f f . . .
                        . . f f f e e e e e e f f f . .
                        . . f f e 2 2 2 2 2 2 e e f . .
                        . . f e 2 f f f f f f 2 e f . .
                        . . f f f f e e e e f f f f . .
                        . f f e f b f 4 4 f b f e f f .
                        . f e e 4 1 f d d f 1 4 e e f .
                        . . f e e d d d d d d e e f . .
                        . . . f e e 4 4 4 4 e e f . . .
                        . . e 4 f 2 2 2 2 2 2 f 4 e . .
                        . . 4 d f 2 2 2 2 2 2 f d 4 . .
                        . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
                        . . . . . f f f f f f . . . . .
                        . . . . . f f . . f f . . . . .
                        """)],
                    500,
                    False)
    pause(50)
forever(on_forever2)

def on_forever3():
    if empezando and dentro and not (menu_abierto) and not (inv_abierto):
        if pj1.y >= 96 and pj1.x >= 64 and pj1.x < 96:
            pj1.say_text("Pulsa A para salir", 100)
            if controller.A.is_pressed():
                salir_casa()
    pause(50)
forever(on_forever3)
