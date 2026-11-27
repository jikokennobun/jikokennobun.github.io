# -*- coding: utf-8 -*-

init python:
    import os

    jp_font_candidates = [
        "C:/Windows/Fonts/YuGothR.ttc",
        "C:/Windows/Fonts/YuGothM.ttc",
        "C:/Windows/Fonts/meiryo.ttc",
        "C:/Windows/Fonts/msgothic.ttc",
    ]

    for jp_font in jp_font_candidates:
        if os.path.exists(jp_font):
            for style_name in ["default", "say_dialogue", "say_label", "button_text", "input"]:
                try:
                    getattr(style, style_name).font = jp_font
                except Exception:
                    pass
            break
