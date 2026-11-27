# -*- coding: utf-8 -*-

label chapter_01_village:
    $ current_chapter_title = "第1章：真偽の村"
    scene bg_village with fade
    show char_knight at left
    show char_knave at right
    guide "ここは真偽の村。騎士は真を語り、悪漢は偽を語ります。"
    protagonist "分かりやすい世界だ。"
    guide "そう思っている間だけは、たいてい分かりやすいものです。"

    $ current_utterance_id = "u001"
    call run_puzzle("p001")

    guide "よろしい。発話は人柄ではなく、条件として読むのです。"
    $ current_utterance_id = "u002"
    call run_puzzle("p002")

    hide char_knight
    hide char_knave
    show char_monk at center
    monk "私は真実を言っているのではありません。"
    monk "証明できることを言っているだけです。"
    protagonist "それは、違うんですか？"
    monk "ええ。そこを混同すると、この国ではすぐに迷子になります。"

    $ current_utterance_id = "u003"
    call run_puzzle("p003")

    monk "真と証明可能性の間には、暗い川があります。橋へ行きなさい。"
    jump chapter_02_tortoise

