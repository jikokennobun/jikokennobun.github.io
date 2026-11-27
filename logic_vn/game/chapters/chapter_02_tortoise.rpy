# -*- coding: utf-8 -*-

label chapter_02_tortoise:
    $ current_chapter_title = "第2章：亀の橋"
    scene bg_bridge with fade
    show char_tortoise at center
    tortoise "君は A を持っている。"
    tortoise "そして、A ならば B も持っている。"
    tortoise "では、なぜ B を持ってよいのかね？"

    $ current_utterance_id = "u004"
    call run_puzzle("p004")
    $ p004_result = _return

    if p004_result["status"] == "branch":
        tortoise "なるほど。公理を一枚足したわけだ。"
    else:
        tortoise "規則として使う。よろしい。では、反対に、公理として足した者はどうなるか見ておこう。"

    $ current_utterance_id = "u005"
    call run_puzzle("p005")
    $ p005_result = _return

    if p005_result["status"] == "ending":
        $ target = p005_result["target"]
        jump expression target

    tortoise "君はやっと、紙ではなく足を動かした。"
    protagonist "規則を命題に変えれば丁寧になると思っていました。"
    tortoise "丁寧さは、ときどき歩行を止める。"
    jump chapter_03_tower

