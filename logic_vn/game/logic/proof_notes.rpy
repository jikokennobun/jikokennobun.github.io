# -*- coding: utf-8 -*-

init python:
    from collections import OrderedDict

    proof_notes = OrderedDict()
    proof_notes["knight_knave"] = {
        "title": u"騎士と悪漢",
        "body": u"騎士は真を語り、悪漢は偽を語る。発話の内容と話者の種類を同時に満たす組を探す。"
    }
    proof_notes["truth_vs_provability"] = {
        "title": u"真理と証明可能性",
        "body": u"φ が真であることと、体系 T が φ を証明できることは一般に異なる。証明僧は真理ではなく Prov_T(φ) を語る。"
    }
    proof_notes["modus_ponens"] = {
        "title": u"modus ponens",
        "body": u"A と A→B から B を得る推論規則。命題として追加するものではなく、規則として使う。"
    }
    proof_notes["axiom_vs_rule"] = {
        "title": u"公理と推論規則",
        "body": u"公理は前提として受け入れる文。推論規則は文から文へ進む操作。規則を命題に変えると、亀はその命題を使う規則をさらに求める。"
    }
    proof_notes["diagonal_mirror"] = {
        "title": u"自己言及の鏡",
        "body": u"ある性質を自分自身に向ける文を作る仕掛け。表層では「私自身は証明されない」と読む。"
    }
    proof_notes["cycle_vs_self_reference"] = {
        "title": u"循環と自己言及",
        "body": u"A が B を指し、B が A を指すことは、A が A 自身について語ることとは違う。固定点的な自己言及は一段深い。"
    }
    proof_notes["unprovability"] = {
        "title": u"証明不能性",
        "body": u"証明できないことは、ただちに偽であることを意味しない。内部証明がないことと、外部から理解できることは区別する。"
    }
    proof_notes["explosion"] = {
        "title": u"矛盾からの爆発",
        "body": u"古典論理では、φ と not φ が同時に得られると任意の ψ が導けてしまう。全てが証明可能になると、区別は壊れる。"
    }

