# -*- coding: utf-8 -*-

label chapter_03_tower:
    $ current_chapter_title = "第3章：対角線の塔"
    scene bg_tower with fade
    show char_witch at center
    witch "好きな性質を一つ選びなさい。"
    witch "その性質を、自分自身に向ける文を作ってあげる。"
    protagonist "自分自身に？"
    witch "鏡は顔を映すだけではないわ。文が文自身を見ることもある。"

    $ current_utterance_id = "u006"
    call run_puzzle("p006")

    mirror "私は、私が証明されないことを語っている。"
    witch "でも、互いに見つめ合うだけの文もある。そこを混同しないで。"

    call run_puzzle("p007")

    witch "固定点の鏡は開いた。あとは、開かない扉へ行きなさい。"
    jump chapter_04_door

