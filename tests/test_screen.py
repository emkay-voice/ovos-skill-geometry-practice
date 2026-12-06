# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The quiz on the screen: what is shown for a question, for its answer and
at the end - and that nothing is shown without a screen."""
import base64
import xml.etree.ElementTree as ET
from unittest.mock import MagicMock

import pytest

from ovos_skill_geometry_practice import screen as screen_mod


def _msg(**data):
    m = MagicMock()
    m.data = data
    return m


@pytest.fixture
def gui(skill, monkeypatch):
    gui = MagicMock()
    gui.connected = True
    monkeypatch.setattr(type(skill), "gui", gui, raising=False)
    monkeypatch.setattr(type(skill), "settings", {}, raising=False)
    monkeypatch.setattr(screen_mod, "RELEASE_AFTER", 0)
    skill.speak_dialog = MagicMock()
    skill.speak = MagicMock()
    return gui


def pictures(gui):
    out = []
    for c in gui.__setitem__.call_args_list:
        if c.args[0] == "image":
            picture = base64.b64decode(c.args[1].split(",", 1)[1]).decode()
            ET.fromstring(picture)  # every picture is well-formed
            out.append(picture)
    return out


def test_area_quiz_shows_question_answer_and_score(skill, gui, monkeypatch):
    monkeypatch.setattr("ovos_skill_geometry_practice.generate_area_perimeter_question",
                        lambda: ("rectangle", "area", {"length": 5, "width": 3}, 15, True))
    skill.listen_for_answer = MagicMock(return_value="15")
    skill.handle_quiz_area_perimeter(_msg())
    shown = pictures(gui)
    assert len(shown) == 11  # five questions, five answers, the score
    assert ">?<" in shown[0] and "5 × 3 = 15" not in shown[0]
    assert "5 × 3 = 15" in shown[1]
    assert "5 / 5" in shown[-1]
    gui.show_page.assert_called_once_with("SYSTEM_ImageFrame", override_idle=True)
    gui.release.assert_called_once()


def test_a_wrong_answer_is_red_and_the_right_one_shown(skill, gui, monkeypatch):
    monkeypatch.setattr("ovos_skill_geometry_practice.generate_pythagoras_question",
                        lambda: (3, 4, 5, True))
    skill.listen_for_answer = MagicMock(return_value="7")
    skill.handle_quiz_pythagoras(_msg())
    shown = pictures(gui)
    assert "√(3² + 4²) = 5" in shown[1]
    assert screen_mod.RED in shown[1]
    assert "0 / 5" in shown[-1]


def test_definition_quiz_shows_the_three_choices(skill, gui):
    skill.listen_for_answer = MagicMock(return_value="a")
    skill.voc_match = MagicMock(side_effect=lambda u, v: v == "choice_a")
    skill.handle_quiz_terms(_msg())
    first = pictures(gui)[0]
    for letter in "ABC":
        assert f">{letter}<" in first


def test_figure_quiz_needs_a_screen(skill, monkeypatch):
    gui = MagicMock()
    gui.connected = False
    monkeypatch.setattr(type(skill), "gui", gui, raising=False)
    monkeypatch.setattr(type(skill), "settings", {}, raising=False)
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock()
    skill.handle_quiz_figures(_msg())
    skill.speak_dialog.assert_called_once_with("needs_screen")
    skill.listen_for_answer.assert_not_called()


def test_figure_quiz_takes_the_name_out_of_a_sentence(skill, gui, monkeypatch):
    monkeypatch.setattr("ovos_skill_geometry_practice.generate_figure_questions",
                        lambda n: ["rhombus", "cube", "cylinder", "hexagon", "cone"])
    answers = iter(["it's a rhombus", "a cube", "cylinder I think", "a pentagon", "cone"])
    skill.listen_for_answer = MagicMock(side_effect=lambda *a, **k: next(answers))
    skill.handle_quiz_figures(_msg())
    final = skill.speak_dialog.call_args_list[-1]
    assert final.args == ("quiz_finished", {"correct": 4, "total": 5})
    assert "4 / 5" in pictures(gui)[-1]


def test_teaching_shows_each_term(skill, gui):
    skill.listen_for_answer = MagicMock(return_value="next")
    skill.voc_match = MagicMock(return_value=False)
    skill.handle_teach_me(_msg(category="2d shapes"))
    shown = pictures(gui)
    assert len(shown) == 8
    assert any("5 × 3 = 15" in p for p in shown)  # the rectangle's worked example


def test_nothing_is_shown_with_pictures_turned_off(skill, monkeypatch):
    gui = MagicMock()
    gui.connected = True
    monkeypatch.setattr(type(skill), "gui", gui, raising=False)
    monkeypatch.setattr(type(skill), "settings", {"show_pictures": False}, raising=False)
    skill.speak_dialog = MagicMock()
    skill.listen_for_answer = MagicMock(return_value="15")
    skill.handle_quiz_area_perimeter(_msg())
    gui.show_page.assert_not_called()
    assert skill.listen_for_answer.call_count == 5


def test_long_definitions_are_wrapped_not_cut_off():
    long = "a three dimensional shape with six rectangular faces, like a box, and more words"
    body = screen_mod.choices([long, "short", "also short"], top=160, size=15)
    assert "box," in body or "box" in body
    assert "…" not in body
