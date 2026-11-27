# -*- coding: utf-8 -*-

define unknown = Character("声", color="#c8c9ff")
define protagonist = Character("主人公", color="#f3e9bf")
define knight = Character("騎士", color="#bfe7ff")
define knave = Character("悪漢", color="#ffc7d3")
define guide = Character("案内人", color="#d9f5d6")
define monk = Character("証明僧", color="#e5ddff")
define tortoise = Character("亀", color="#c7f0c2")
define witch = Character("固定点魔女", color="#ffd2f0")
define mirror = Character("鏡の文", color="#d7e9ff")
define gatekeeper = Character("門番", color="#ffe6a7")

image bg_void = Solid("#090d18")
image bg_village = Solid("#1d352f")
image bg_bridge = Solid("#24304a")
image bg_tower = Solid("#241f3a")
image bg_door = Solid("#19151f")
image bg_broken = Solid("#330d18")

image char_protagonist = Text("x", size=120, color="#f3e9bf")
image char_knight = Text("騎士", size=82, color="#bfe7ff")
image char_knave = Text("悪漢", size=82, color="#ffc7d3")
image char_monk = Text("証明僧", size=76, color="#e5ddff")
image char_tortoise = Text("亀", size=120, color="#c7f0c2")
image char_witch = Text("固定点魔女", size=66, color="#ffd2f0")
image char_gatekeeper = Text("門番", size=90, color="#ffe6a7")

label start:
    $ reset_logic_state()
    show screen logic_hud
    jump chapter_00_intro

label run_puzzle(puzzle_id):
    $ last_puzzle_id = puzzle_id
    while True:
        call screen puzzle_screen(puzzle_id)
        $ result = process_puzzle_choice(puzzle_id, _return)
        $ last_puzzle_result = result
        $ feedback = result["feedback"]

        if result["status"] == "correct":
            "正解。"
            "[feedback]"
            return result

        elif result["status"] == "branch":
            "[feedback]"
            return result

        elif result["status"] == "loop":
            "[feedback]"
            "亀は満足そうに、しかし一歩も動かずに待っている。"

        elif result["status"] == "ending":
            "[feedback]"
            return result

        else:
            "まだ整合していない。"
            "[feedback]"
            "もう一度、発話と形式化を見直してみよう。"
