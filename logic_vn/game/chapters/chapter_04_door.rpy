# -*- coding: utf-8 -*-

label chapter_04_door:
    $ current_chapter_title = "第4章：証明不能な扉"
    scene bg_door with fade
    show char_gatekeeper at center
    gatekeeper "この門は、安全でなければ開きません。"
    protagonist "なら、安全であることを証明します。"
    gatekeeper "この門の内側では、それはできません。"
    protagonist "……証明できないなら、危険なのでは？"
    gatekeeper "証明できないことと、偽であることは違います。"

    $ current_utterance_id = "u008"
    call run_puzzle("p008")
    call run_puzzle("p009")

    gatekeeper "最後に問います。"
    $ current_utterance_id = "u010"
    call run_puzzle("p010")
    $ final_result = _return
    $ final_target = final_result.get("target", ending_label_from_state())
    jump expression final_target

