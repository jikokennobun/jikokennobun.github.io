# -*- coding: utf-8 -*-

screen puzzle_screen(puzzle_id):
    style_prefix "puzzle"
    modal True
    zorder 180
    $ p = puzzles[puzzle_id]
    add Solid("#070a12ee")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1120
        ysize 650
        background "#151b29f4"
        xpadding 28
        ypadding 22
        vbox:
            spacing 14
            hbox:
                xfill True
                vbox:
                    spacing 2
                    text p["title"] size 34 color "#f6e6a9"
                    text "選択肢ベースの論理パズル" size 18 color "#93a4bd"
                if p.get("utterance_id"):
                    textbutton "発話解析" xalign 1.0 action Show("utterance_analysis", utterance_id=p["utterance_id"])

            frame:
                xfill True
                background "#22283a"
                xpadding 18
                ypadding 14
                text p["question"] size 25 color "#f8fafc"

            frame:
                xfill True
                background "#101522"
                xpadding 18
                ypadding 12
                vbox:
                    spacing 4
                    text "形式化メモ" size 18 color "#93c5fd"
                    text p["analysis"] size 21 color "#dbeafe"

            vbox:
                spacing 8
                for choice in p["choices"]:
                    textbutton choice["text"]:
                        xfill True
                        action Return(choice["id"])

style puzzle_button:
    background "#293145"
    hover_background "#405276"
    insensitive_background "#202636"
    xpadding 14
    ypadding 10

style puzzle_button_text:
    color "#f6f1df"
    hover_color "#ffffff"
    size 23
