# -*- coding: utf-8 -*-

label ending_consistency:
    hide screen logic_hud
    scene bg_door with fade
    show char_gatekeeper at center
    gatekeeper "あなたは、この国の内側だけで扉を証明しようとはしなかった。"
    protagonist "証明できないことを、危険だと決めつけなかっただけです。"
    gatekeeper "それで十分です。証明不能性は、穴ではなく境界です。"
    "扉の輪郭が、黒板に引いた補助線のように白く浮かんだ。"
    "鍵は鳴らなかった。証明も出なかった。ただ、扉は静かに開いた。"
    centered "{size=44}END-A：無矛盾エンド{/size}\n\n証明できないものが残っている限り、この国はまだ壊れていない。"
    return

label ending_contradiction:
    hide screen logic_hud
    scene bg_broken with fade
    show char_knight at left
    show char_knave at right
    "証明完了。"
    "証明完了。証明完了。証明完了。"
    "扉は出口であり、出口ではなかった。騎士は騎士であり、悪漢でもあった。"
    knight "私は真を語る。私は偽を語る。どちらも証明済みだ。"
    knave "開く。開かない。ここにいる。ここにはいない。"
    "矛盾から任意の文が流れ出し、国は自分の境界を失った。"
    centered "{size=44}END-B：矛盾エンド{/size}\n\nすべてが証明された。だから、何も分からなくなった。"
    return

label ending_tortoise:
    hide screen logic_hud
    scene bg_bridge with fade
    show char_tortoise at center
    tortoise "なるほど。では、その結論へ進むことを許す規則はどこにあるのかね？"
    protagonist "その規則を、もう一つの公理として……"
    tortoise "では、その公理を使う規則はどこにあるのかね？"
    "橋の上で、紙は厚くなった。足元の川は少しも近づかなかった。"
    centered "{size=44}END-C：亀エンド{/size}\n\n亀は結論を拒んでいたのではない。君が規則を使う瞬間を待っていたのだ。"
    return

label ending_incomplete:
    hide screen logic_hud
    scene bg_void with fade
    "扉の前で、理解はまだ輪郭を持たなかった。"
    "真、証明可能性、証明不能性。そのどれかがまだ混ざっている。"
    centered "{size=44}未完エンド{/size}\n\nノートを読み返し、もう一度扉へ向かおう。"
    return

