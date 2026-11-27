# -*- coding: utf-8 -*-

init python:
    from collections import OrderedDict

    puzzles = OrderedDict()

    puzzles["p001"] = {
        "title": u"P001：騎士と悪漢の基本",
        "utterance_id": "u001",
        "question": u"A「B は悪漢だ」\nB「A は騎士だ」\nA と B は何者だろうか？",
        "analysis": u"A says N(B) / B says K(A)。真を語る者と偽を語る者の条件を同時に満たす。",
        "choices": [
            {"id": "1", "text": u"A は騎士、B は騎士", "result": "wrong", "feedback": u"二人とも騎士なら A の「B は悪漢だ」が偽になる。"},
            {"id": "2", "text": u"A は騎士、B は悪漢", "result": "correct", "feedback": u"A の発話は真、B の発話は偽。条件が整合する。"},
            {"id": "3", "text": u"A は悪漢、B は騎士", "result": "wrong", "feedback": u"B が騎士なら「A は騎士だ」が真でなければならない。"},
            {"id": "4", "text": u"A は悪漢、B は悪漢", "result": "wrong", "feedback": u"A が悪漢なら「B は悪漢だ」は偽でなければならないが、B も悪漢としている。"}
        ],
        "on_correct": [("flag", "knows_knight_knave", True), ("note", "knight_knave")]
    }

    puzzles["p002"] = {
        "title": u"P002：同じ発話をする二人",
        "utterance_id": "u002",
        "question": u"A「私たちは同じ種類だ」\nB「私たちは違う種類だ」\n整合する組はどれか？",
        "analysis": u"A の発話は「同じ種類」。B の発話は「違う種類」。二つは反対の主張になる。",
        "choices": [
            {"id": "1", "text": u"A は騎士、B は騎士", "result": "wrong", "feedback": u"二人とも騎士なら、反対の発話が両方真になってしまう。"},
            {"id": "2", "text": u"A は騎士、B は悪漢", "result": "wrong", "feedback": u"この場合、A の「同じ種類だ」は偽なので騎士に合わない。"},
            {"id": "3", "text": u"A は悪漢、B は騎士", "result": "correct", "feedback": u"A の発話は偽、B の発話は真。整合する。"},
            {"id": "4", "text": u"A は悪漢、B は悪漢", "result": "wrong", "feedback": u"二人とも悪漢なら A の発話は真になってしまう。"}
        ],
        "on_correct": [("note", "knight_knave")]
    }

    puzzles["p003"] = {
        "title": u"P003：証明僧の登場",
        "utterance_id": "u003",
        "question": u"証明僧は言う。\n「私は、真であることではなく、証明できることだけを語ります。」\n正しい理解はどれか？",
        "analysis": u"ここで見る対象は φ そのものではなく Prov_T(φ)。",
        "choices": [
            {"id": "1", "text": u"S の発話はすべて真である", "result": "wrong", "feedback": u"証明できることと真であることは、まだ区別されていない。"},
            {"id": "2", "text": u"S の発話はすべて証明可能である", "result": "correct", "feedback": u"証明僧は真理ではなく、この国の規則で証明できることを語る。"},
            {"id": "3", "text": u"S の発話はすべて偽である", "result": "wrong", "feedback": u"偽であるとは言っていない。証明可能性の話をしている。"},
            {"id": "4", "text": u"S は騎士と同じである", "result": "wrong", "feedback": u"騎士は真を語る。証明僧は証明可能な文を語る。"}
        ],
        "on_correct": [("flag", "knows_truth_vs_provability", True), ("note", "truth_vs_provability")]
    }

    puzzles["p004"] = {
        "title": u"P004：亀の橋 I",
        "utterance_id": "u004",
        "question": u"亀「君は A を持っている。そして A ならば B も持っている。では、なぜ B を持ってよいのかね？」",
        "analysis": u"A, A→B から B へ進むには modus ponens を規則として使う。",
        "choices": [
            {"id": "1", "text": u"B を直接主張する", "result": "wrong", "feedback": u"結論を先取りしているだけで、A と A→B から進む理由になっていない。"},
            {"id": "2", "text": u"A∧(A→B)→B を公理として足す", "result": "branch", "target": "p005", "feedback": u"亀はうなずいた。だが、その新しい公理を使う規則をまだ求めている。"},
            {"id": "3", "text": u"modus ponens を規則として使う", "result": "correct", "feedback": u"前提から結論へ進む操作として扱えば、橋板が一枚だけ現れる。"},
            {"id": "4", "text": u"亀を説得する", "result": "wrong", "feedback": u"亀は説得ではなく、許可された推論の形を求めている。"}
        ],
        "on_correct": [("flag", "knows_modus_ponens", True), ("note", "modus_ponens"), ("note", "axiom_vs_rule")]
    }

    puzzles["p005"] = {
        "title": u"P005：亀の橋 II",
        "utterance_id": "u005",
        "question": u"亀「その新しい公理を使うための規則は、どこにあるのかね？」\n無限後退を止めるにはどうする？",
        "analysis": u"規則を命題として足すほど、その命題を使うための規則が必要になる。",
        "choices": [
            {"id": "1", "text": u"さらに公理を足す", "result": "loop", "feedback": u"公理は増えたが、それを使う規則はまだ橋の外にある。"},
            {"id": "2", "text": u"さらにその公理を使う公理を足す", "result": "loop", "feedback": u"亀はもう一枚、もう一枚と紙を求める。橋は紙で埋まり、足場にはならない。"},
            {"id": "3", "text": u"規則として modus ponens を使う", "result": "correct", "feedback": u"命題を増やすのではなく、推論の操作として使う。亀はようやく道を空ける。"},
            {"id": "4", "text": u"議論をやめて亀と座る", "result": "ending", "target": "ending_tortoise", "feedback": u"結論は遠ざかり、橋の上には問いだけが残る。"}
        ],
        "on_correct": [("flag", "knows_modus_ponens", True), ("note", "modus_ponens"), ("note", "axiom_vs_rule")]
    }

    puzzles["p006"] = {
        "title": u"P006：鏡の文",
        "utterance_id": "u006",
        "question": u"三つの鏡がある。\n鏡A「鏡Aの文は証明されない」\n鏡B「鏡Cの文は証明されない」\n鏡C「鏡Bの文は偽である」\n固定点的な自己言及に一番近いものはどれか？",
        "analysis": u"自分自身の証明可能性について語っている文を探す。",
        "choices": [
            {"id": "1", "text": u"鏡A", "result": "correct", "feedback": u"鏡Aは鏡A自身の証明不能性を語っている。"},
            {"id": "2", "text": u"鏡B", "result": "wrong", "feedback": u"鏡Bは鏡Cについて語っている。"},
            {"id": "3", "text": u"鏡C", "result": "wrong", "feedback": u"鏡Cは鏡Bについて語っている。"},
            {"id": "4", "text": u"三つとも同じ", "result": "wrong", "feedback": u"相互参照と自己言及は区別する必要がある。"}
        ],
        "on_correct": [("flag", "opened_diagonal_mirror", True), ("note", "diagonal_mirror")]
    }

    puzzles["p007"] = {
        "title": u"P007：単なる循環と自己言及",
        "utterance_id": "u006",
        "question": u"A「B は証明されない」\nB「A は証明されない」\nこれは「A が自分自身の証明不能性を語っている」と言えるか？",
        "analysis": u"A は B を指し、B は A を指す。A 単体が A 自身について語っているわけではない。",
        "choices": [
            {"id": "1", "text": u"言える", "result": "wrong", "feedback": u"参照が戻ってくることと、自分自身を直接語ることは違う。"},
            {"id": "2", "text": u"言えない", "result": "correct", "feedback": u"互いに参照し合っているが、固定点的な自己言及とは区別できる。"},
            {"id": "3", "text": u"古典論理なら言える", "result": "wrong", "feedback": u"論理体系の種類以前に、参照の形が異なる。"},
            {"id": "4", "text": u"亀だけが知っている", "result": "wrong", "feedback": u"亀に預けると橋まで戻される。ここでは構造を見よう。"}
        ],
        "on_correct": [("note", "cycle_vs_self_reference")]
    }

    puzzles["p008"] = {
        "title": u"P008：証明不能な扉 I",
        "utterance_id": "u008",
        "question": u"扉に書かれている。\n「この扉が安全であることは、この国の内側の規則では証明できない。」\nこの文が主張していることに最も近いものはどれか？",
        "analysis": u"not Prov_T(Safe(Door)) と not Safe(Door) を混同しない。",
        "choices": [
            {"id": "1", "text": u"扉は安全ではない", "result": "wrong", "feedback": u"証明できないことから、ただちに偽は出ない。"},
            {"id": "2", "text": u"扉は安全であると内部証明できない", "result": "correct", "feedback": u"主張は内部証明の不在についてであり、扉の危険性そのものではない。"},
            {"id": "3", "text": u"扉は存在しない", "result": "wrong", "feedback": u"存在ではなく、安全性の内部証明について語っている。"},
            {"id": "4", "text": u"扉は必ず開く", "result": "wrong", "feedback": u"開くかどうかはまだ結論されていない。"}
        ],
        "on_correct": [("note", "unprovability")]
    }

    puzzles["p009"] = {
        "title": u"P009：証明不能な扉 II",
        "utterance_id": "u008",
        "question": u"「安全であると証明できない」から、何が言えるか。",
        "analysis": u"not Prov_T(φ) と not φ は違う。",
        "choices": [
            {"id": "1", "text": u"安全ではない", "result": "wrong", "feedback": u"証明不能性を偽性に読み替えている。"},
            {"id": "2", "text": u"危険である", "result": "wrong", "feedback": u"危険であることも、まだ導かれていない。"},
            {"id": "3", "text": u"内部証明がない、または見つかっていない", "result": "correct", "feedback": u"証明できないことは、偽であることと同じではない。"},
            {"id": "4", "text": u"矛盾している", "result": "wrong", "feedback": u"証明不能な文があることは、ただちに矛盾ではない。"}
        ],
        "on_correct": [("flag", "understands_unprovability", True), ("note", "unprovability")]
    }

    puzzles["p010"] = {
        "title": u"P010：最後の選択",
        "utterance_id": "u010",
        "question": u"門番「この国が壊れていないことを、この国の内側の規則だけで証明しなさい。できるなら、扉は開くでしょう。」\nどう答える？",
        "analysis": u"内部で Con(T) を証明しようとするか、証明不能性を受け入れて外側から眺めるか。",
        "choices": [
            {"id": "1", "text": u"この国の無矛盾性を内部で証明する", "result": "ending", "target": "ending_contradiction", "feedback": u"国は自分自身を閉じ込める証明を吐き出し始める。"},
            {"id": "2", "text": u"矛盾を仮定して、扉が開くことを導く", "result": "ending", "target": "ending_contradiction", "feedback": u"矛盾から任意の結論があふれ出す。"},
            {"id": "3", "text": u"内部証明できないことを受け入れ、外側から扉を見る", "result": "ending", "target": "ending_consistency", "feedback": u"証明できないことを、偽とも危険とも混同しない。"},
            {"id": "4", "text": u"亀に相談する", "result": "ending", "target": "ending_tortoise", "feedback": u"亀はゆっくり首を伸ばし、最初の前提から聞き直した。"}
        ]
    }

    def get_choice_by_id(puzzle_id, choice_id):
        for choice in puzzles[puzzle_id]["choices"]:
            if choice["id"] == choice_id:
                return choice
        return None

    def process_puzzle_choice(puzzle_id, choice_id):
        increment_attempt(puzzle_id)
        puzzle = puzzles[puzzle_id]
        choice = get_choice_by_id(puzzle_id, choice_id)
        if choice is None:
            return {"status": "wrong", "feedback": u"選択が読み取れなかった。"}

        status = choice.get("result", "wrong")
        feedback = choice.get("feedback", u"")

        if status == "correct":
            mark_solved(puzzle_id)
            apply_logic_effects(puzzle.get("on_correct", []))
            apply_logic_effects(choice.get("effects", []))
            return {"status": "correct", "feedback": feedback}

        if status == "branch":
            apply_logic_effects(choice.get("effects", []))
            return {"status": "branch", "target": choice.get("target"), "feedback": feedback}

        if status == "loop":
            renpy.store.tortoise_loop_count += 1
            renpy.store.misused_mp_as_axiom = True
            unlock_note("axiom_vs_rule")
            if renpy.store.tortoise_loop_count >= 3 and not renpy.store.knows_modus_ponens:
                return {"status": "ending", "target": "ending_tortoise", "feedback": u"公理は三重に積まれた。亀はまだ、その紙を読むための規則を求めている。"}
            return {"status": "loop", "feedback": feedback}

        if status == "ending":
            target = choice.get("target", ending_label_from_state())
            if target == "ending_contradiction":
                renpy.store.derived_contradiction = True
                unlock_note("explosion")
            return {"status": "ending", "target": target, "feedback": feedback}

        return {"status": "wrong", "feedback": feedback}

