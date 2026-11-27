# -*- coding: utf-8 -*-

screen logic_hud():
    style_prefix "logic_hud"
    zorder 90
    hbox:
        xalign 0.98
        yalign 0.02
        spacing 8
        textbutton "証明ノート" action Show("proof_notebook")
        if current_utterance_id:
            textbutton "発話解析" action Show("utterance_analysis", utterance_id=current_utterance_id)

screen proof_notebook():
    style_prefix "proof_notebook"
    modal True
    zorder 200
    add Solid("#05070dcc")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1040
        ysize 620
        background "#161a24f0"
        xpadding 28
        ypadding 24
        vbox:
            spacing 14
            hbox:
                xfill True
                text "証明ノート" size 36 color "#f0e7c8"
                textbutton "閉じる" xalign 1.0 action Hide("proof_notebook")

            text "獲得済みの概念だけ本文を読めます。未解放の項目は ??? と表示されます。" size 20 color "#bcc6d8"

            viewport:
                mousewheel True
                draggable True
                scrollbars "vertical"
                yfill True
                vbox:
                    spacing 12
                    for note_id, note in proof_notes.items():
                        frame:
                            xfill True
                            background "#222738"
                            xpadding 18
                            ypadding 14
                            vbox:
                                spacing 6
                                if note_id in unlocked_notes:
                                    text note["title"] size 26 color "#f6e6a9"
                                    text note["body"] size 22 color "#eef3ff"
                                else:
                                    text "???" size 26 color "#79839a"
                                    text "この概念はまだ物語の中で獲得されていない。" size 20 color "#79839a"

style logic_hud_button:
    background "#1d2537dd"
    hover_background "#33476d"
    xpadding 12
    ypadding 7

style logic_hud_button_text:
    color "#f1ead0"
    hover_color "#ffffff"
    size 20
