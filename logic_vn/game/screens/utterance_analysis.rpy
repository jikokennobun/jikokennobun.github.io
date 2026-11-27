# -*- coding: utf-8 -*-

screen utterance_analysis(utterance_id=None):
    style_prefix "utterance_analysis"
    modal True
    zorder 210
    $ data = utterances.get(utterance_id or current_utterance_id, None)
    add Solid("#02040acc")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 920
        ysize 500
        background "#111827f2"
        xpadding 26
        ypadding 22
        vbox:
            spacing 16
            hbox:
                xfill True
                text "発話解析パネル" size 34 color "#dbeafe"
                textbutton "閉じる" xalign 1.0 action Hide("utterance_analysis")

            if data:
                text data["title"] size 26 color "#f6e6a9"
                frame:
                    xfill True
                    background "#1f2937"
                    xpadding 16
                    ypadding 12
                    vbox:
                        spacing 8
                        text "表層発話" size 19 color "#93c5fd"
                        text data["surface"] size 24 color "#f8fafc"
                frame:
                    xfill True
                    background "#1f2937"
                    xpadding 16
                    ypadding 12
                    vbox:
                        spacing 8
                        text "形式化" size 19 color "#93c5fd"
                        text data["formula"] size 24 color "#f8fafc"
                text data["note"] size 22 color "#d6e3f5"
            else:
                text "解析できる発話はまだ選ばれていない。" size 24 color "#d6e3f5"
