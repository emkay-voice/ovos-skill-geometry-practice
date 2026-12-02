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

"""Writes docs/screens.svg: what the quizzes look like on a screen, for the
README. Needs the skill installed (pip install -e .).

    python tools/screens.py [lang]
"""
import sys
from pathlib import Path
from unittest.mock import MagicMock

import ovos_skill_geometry_practice as skill_module
from ovos_skill_geometry_practice import screen as S

ROOT = Path(__file__).resolve().parents[1]


def skill(lang):
    s = skill_module.GeometryPractice.__new__(skill_module.GeometryPractice)
    s.log = MagicMock()
    s.skill_id = "ovos-skill-geometry-practice.docs"
    s.status = MagicMock()
    type(s).lang = lang
    s.res_dir = str(ROOT)
    s._lang_resources = {}
    return s


def screens(s):
    return [
        S.progress([True], 5) + s._numeric_picture("rectangle", "area", {"length": 7, "width": 4}),
        S.progress([True, True], 5) + s._numeric_picture("pythagorean", None, {"leg_a": 6, "leg_b": 8}, 10, True)
        + S.verdict(True),
        S.progress([True, False], 5) + s._definition_picture("rhombus", ["hexagon", "rhombus", "square"],
                                                             picked=0, correct=1) + S.verdict(False),
        S.progress([True], 5) + s._figure_picture("cylinder"),
        s._teach_picture("_pythagorean"),
        S.progress([True, True, False, True, True], 5) + S.score(4, 5),
    ]


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "en-us"
    size, gap = 260, 16
    bodies = screens(skill(lang))
    cells = "".join(
        f'<g transform="translate({i * (size + gap)} 0) scale({size / 400})">'
        f'<rect width="400" height="400" rx="28" fill="#000" stroke="#333" stroke-width="4"/>{b}</g>'
        for i, b in enumerate(bodies))
    width = len(bodies) * (size + gap) - gap
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {size}" fill="none" '
           f'stroke-linecap="round" stroke-linejoin="round">{cells}</svg>\n')
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "screens.svg").write_text(out, encoding="utf-8")
    print("docs/screens.svg:", len(bodies), "screens")


if __name__ == "__main__":
    main()
