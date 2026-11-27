# -*- coding: utf-8 -*-

default knows_knight_knave = False
default knows_modus_ponens = False
default misused_mp_as_axiom = False
default knows_truth_vs_provability = False
default opened_diagonal_mirror = False
default understands_unprovability = False
default derived_contradiction = False
default tortoise_loop_count = 0

default unlocked_notes = []
default solved_puzzles = []
default puzzle_attempts = {}
default current_utterance_id = None
default current_chapter_title = ""
default last_puzzle_id = None
default last_puzzle_result = None

init python:
    def reset_logic_state():
        s = renpy.store
        s.knows_knight_knave = False
        s.knows_modus_ponens = False
        s.misused_mp_as_axiom = False
        s.knows_truth_vs_provability = False
        s.opened_diagonal_mirror = False
        s.understands_unprovability = False
        s.derived_contradiction = False
        s.tortoise_loop_count = 0
        s.unlocked_notes = []
        s.solved_puzzles = []
        s.puzzle_attempts = {}
        s.current_utterance_id = None
        s.current_chapter_title = ""
        s.last_puzzle_id = None
        s.last_puzzle_result = None

    def unlock_note(note_id):
        if note_id not in renpy.store.unlocked_notes:
            renpy.store.unlocked_notes.append(note_id)

    def mark_solved(puzzle_id):
        if puzzle_id not in renpy.store.solved_puzzles:
            renpy.store.solved_puzzles.append(puzzle_id)

    def set_logic_flag(flag_name, value=True):
        setattr(renpy.store, flag_name, value)

    def increment_attempt(puzzle_id):
        attempts = renpy.store.puzzle_attempts
        attempts[puzzle_id] = attempts.get(puzzle_id, 0) + 1
        return attempts[puzzle_id]

    def apply_logic_effects(effects):
        if not effects:
            return
        for effect in effects:
            kind = effect[0]
            if kind == "flag":
                set_logic_flag(effect[1], effect[2])
            elif kind == "note":
                unlock_note(effect[1])
            elif kind == "loop":
                renpy.store.tortoise_loop_count += effect[1]
            elif kind == "contradiction":
                renpy.store.derived_contradiction = True

    def ending_label_from_state():
        s = renpy.store
        if s.derived_contradiction:
            return "ending_contradiction"
        if s.tortoise_loop_count >= 3 and not s.knows_modus_ponens:
            return "ending_tortoise"
        if s.understands_unprovability and s.knows_truth_vs_provability and s.knows_modus_ponens:
            return "ending_consistency"
        return "ending_incomplete"

