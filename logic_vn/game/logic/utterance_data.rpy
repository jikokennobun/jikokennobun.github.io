# -*- coding: utf-8 -*-

init python:
    utterances = {
        "u001": {
            "title": u"P001：二人の番人",
            "surface": u"A「B は悪漢だ」\nB「A は騎士だ」",
            "formula": u"A says N(B)\nB says K(A)",
            "note": u"K(x) は x が騎士、N(x) は x が悪漢。騎士の発話は真、悪漢の発話は偽として整合する組を探す。"
        },
        "u002": {
            "title": u"P002：同じ発話をする二人",
            "surface": u"A「私たちは同じ種類だ」\nB「私たちは違う種類だ」",
            "formula": u"A says K(A) ↔ K(B)\nB says K(A) ↔ N(B)",
            "note": u"二つの発話は互いに反対の内容を言っている。両者が同時に騎士、または同時に悪漢であることはできない。"
        },
        "u003": {
            "title": u"P003：証明僧の発話",
            "surface": u"私は、真であることではなく、証明できることだけを語ります。",
            "formula": u"monk says Prov_T(φ), not necessarily φ",
            "note": u"真理値そのものではなく、体系 T の中で証明できるかどうかに注目する。"
        },
        "u004": {
            "title": u"P004：亀の橋",
            "surface": u"A がある。A→B もある。では B へ進んでよいのはなぜか。",
            "formula": u"A, A→B ⊢ B by modus ponens",
            "note": u"ここで必要なのは新しい命題ではなく、すでにある前提を使う推論規則。"
        },
        "u005": {
            "title": u"P005：亀の後退",
            "surface": u"A∧(A→B)→B を公理に足したら、それを使う規則はどこにあるのか。",
            "formula": u"Adding a formula does not explain the rule that applies it.",
            "note": u"規則を命題に変えると、その命題を適用するための別の規則が必要になり、後退が続く。"
        },
        "u006": {
            "title": u"P006：鏡の文",
            "surface": u"鏡A「鏡Aの文は証明されない」",
            "formula": u"G ↔ not Prov_T(\"G\")",
            "note": u"鏡Aは自分自身の証明可能性について語っている。これが固定点的な自己言及に近い。"
        },
        "u008": {
            "title": u"P008：証明不能な扉",
            "surface": u"この扉が安全であることは、この国の内側の規則では証明できない。",
            "formula": u"not Prov_T(Safe(Door))",
            "note": u"主張しているのは Safe(Door) の否定ではなく、体系 T の内部で Safe(Door) を証明できないこと。"
        },
        "u010": {
            "title": u"P010：最後の選択",
            "surface": u"この国が壊れていないことを、この国の内側の規則だけで証明しなさい。",
            "formula": u"Prov_T(Con(T)) ?",
            "note": u"十分強い無矛盾な体系は、自分自身の無矛盾性を内部だけでは証明できない、という雰囲気を物語化している。"
        }
    }

