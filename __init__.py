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

"""
Interactive geometry quizzes and teach-then-practice: glossary term
recognition (multiple choice), area/perimeter/circumference
calculation, and Pythagoras' theorem.

Depends on ovos-skill-geometry directly for its glossary, formulas,
and computation functions (GLOSSARY, resolve_term(), rectangle_area(),
pythagorean_hypotenuse(), PYTHAGOREAN_TRIPLES, etc) rather than
duplicating them - the same relationship
ovos-skill-geography-practice has with ovos-skill-geography.

THE REAL DIFFERENCE FROM THE REST OF THIS PROJECT FAMILY: most
*-practice skills construct every quiz problem so the answer is
exact (no tolerance needed at all). Geometry can't always do that -
circle area/circumference (uses pi) and a Pythagorean hypotenuse from
non-triple legs are GENUINELY irrational. This is the first skill in
the family to use a real tolerance-band grade (see
within_tolerance() and DEVELOPMENT.md) rather than construct-exact.
Where exact construction IS possible (rectangle/square/triangle
area/perimeter, and triple-based Pythagoras), it's still used -
tolerance is the exception, not the default, even here.
"""

import random

import functools
import threading

from ovos_bus_client.message import Message
from ovos_bus_client.session import SessionManager
from ovos_workshop.skills import OVOSSkill
from ovos_workshop.decorators import intent_handler

from ovos_skill_geometry import (
    GLOSSARY,
    GLOSSARY_NAMES,
    resolve_term,
    term_name,
    term_definition,
    FORMULA_PROPERTIES,
    formula_words,
    rectangle_area,
    rectangle_perimeter,
    square_area,
    square_perimeter,
    triangle_area,
    circle_area,
    circle_circumference,
    pythagorean_hypotenuse,
    PYTHAGOREAN_TRIPLES,
    format_number,
    parse_number,
)
from ovos_skill_geometry.figures import figure, equation, has_figure

from .screen import QuizScreen, choices, text, BLUE, GREEN, WHITE

NUM_QUIZ_QUESTIONS = 5
TOLERANCE_PERCENT = 0.02  # 2% - see DEVELOPMENT.md for why this exists at all
DECIMAL_GRADING_EPSILON = 0.01  # float-representation guard ONLY, not a real tolerance - see ovos-skill-math-practice's DEVELOPMENT.md precedent


# ---------------------------------------------------------------
# Grading - the ONE place in this project family that uses a real
# tolerance-band, alongside exact grading (still used wherever
# construction makes it possible). See DEVELOPMENT.md.
# ---------------------------------------------------------------

def within_tolerance(value, correct, tolerance_percent=TOLERANCE_PERCENT):
    """A REAL tolerance-band, not a float-representation guard - used
    only for genuinely irrational correct values (circle area/
    circumference, non-triple Pythagoras). Percentage-based rather
    than a fixed absolute margin, since geometry answers here range
    from single digits to hundreds - a fixed margin would be far too
    loose for small values and far too strict for large ones."""
    if correct == 0:
        return abs(value) < 0.01
    return abs(value - correct) / abs(correct) <= tolerance_percent


def grade_numeric_response(response_raw, correct_value, exact, lang):
    """exact=True: DECIMAL_GRADING_EPSILON (float-representation
    guard only, matching ovos-skill-math-practice's decimal
    precedent). exact=False: within_tolerance() (a real % margin,
    the genuinely-irrational case)."""
    value = parse_number(response_raw, lang)
    if value is None:
        return False
    if exact:
        return abs(value - correct_value) < DECIMAL_GRADING_EPSILON
    return within_tolerance(value, correct_value)


# ---------------------------------------------------------------
# Question generation
# ---------------------------------------------------------------

def generate_definition_question(term_key=None):
    """Returns (key, choices, correct_index) for a 3-way multiple-
    choice 'which of these is the definition of a {term}' question.
    Distractors are OTHER glossary entries' REAL definitions from the
    SAME category (term/shape2d/shape3d) - guaranteed well-formed,
    true sentences, never invented wrong text, and at least plausible
    since they're the same kind of thing (a shape's wrong options are
    other shapes, not random terms)."""
    keys = list(GLOSSARY.keys())
    key = term_key or random.choice(keys)
    category = GLOSSARY[key]
    same_category = [k for k in keys if GLOSSARY[k] == category and k != key]
    distractor_count = min(2, len(same_category))
    distractors = random.sample(same_category, distractor_count)
    choices = [key] + distractors
    random.shuffle(choices)
    return key, choices, choices.index(key)


def generate_area_perimeter_question():
    """Returns (shape, prop, dims, correct_value, exact). rectangle/
    square/triangle are always constructed from integer dimensions,
    so their area/perimeter is always exact (an integer, or - for
    triangle - a clean X.5, still exactly representable, not
    irrational). circle is the one genuinely irrational case here
    (pi) - exact=False, needs within_tolerance()."""
    shape = random.choice(["rectangle", "square", "triangle", "circle"])
    prop = random.choice(FORMULA_PROPERTIES[shape])
    if shape == "rectangle":
        length, width = random.randint(2, 20), random.randint(2, 20)
        dims = {"length": length, "width": width}
        value = rectangle_area(length, width) if prop == "area" else rectangle_perimeter(length, width)
        exact = True
    elif shape == "square":
        side = random.randint(2, 20)
        dims = {"side": side}
        value = square_area(side) if prop == "area" else square_perimeter(side)
        exact = True
    elif shape == "triangle":
        base, height = random.randint(2, 20), random.randint(2, 20)
        dims = {"base": base, "height": height}
        value = triangle_area(base, height)
        exact = True
    else:  # circle
        radius = random.randint(2, 15)
        dims = {"radius": radius}
        value = circle_area(radius) if prop == "area" else circle_circumference(radius)
        exact = False
    return shape, prop, dims, value, exact


def generate_pythagoras_question():
    """Returns (leg_a, leg_b, hypotenuse, exact). Half the time, a
    known Pythagorean triple (exact integer hypotenuse, no tolerance
    needed) - the other half, arbitrary integer legs (a genuinely
    irrational hypotenuse the vast majority of the time, needs
    within_tolerance())."""
    if random.random() < 0.5:
        a, b, c = random.choice(PYTHAGOREAN_TRIPLES)
        if random.random() < 0.5:
            a, b = b, a
        return a, b, c, True
    leg_a, leg_b = random.randint(2, 20), random.randint(2, 20)
    return leg_a, leg_b, pythagorean_hypotenuse(leg_a, leg_b), False


def generate_figure_questions(count):
    """`count` different shapes (2D and 3D) for the "what is this figure
    called" quiz - only shapes, since a term (radius, area) is a part of a
    figure, not a figure of its own."""
    shapes = [k for k, cat in GLOSSARY.items() if cat in ("shape2d", "shape3d") and has_figure(k)]
    return random.sample(shapes, min(count, len(shapes)))


# ---------------------------------------------------------------
# Category resolution for teach mode - hand-authored (only 3
# categories), not sourced anywhere - see ovos-skill-geometry's
# GLOSSARY category field ("term"/"shape2d"/"shape3d").
# ---------------------------------------------------------------
CATEGORY_NAMES = {
    "en-us": {"term": "terms", "shape2d": "2d shapes", "shape3d": "3d shapes"},
    "da-dk": {"term": "termer", "shape2d": "2d former", "shape3d": "3d former"},
    "de-de": {"term": "begriffe", "shape2d": "2d formen", "shape3d": "3d formen"},
    "fr-fr": {"term": "termes", "shape2d": "formes en 2d", "shape3d": "formes en 3d"},
    "es-es": {"term": "términos", "shape2d": "formas en 2d", "shape3d": "formas en 3d"},
    "it-it": {"term": "termini", "shape2d": "figure 2d", "shape3d": "figure 3d"},
    "nl-nl": {"term": "begrippen", "shape2d": "2d figuren", "shape3d": "3d figuren"},
    "pt-pt": {"term": "termos", "shape2d": "figuras 2d", "shape3d": "figuras 3d"},
    "pt-br": {"term": "termos", "shape2d": "figuras 2d", "shape3d": "figuras 3d"},
    "ca-es": {"term": "termes", "shape2d": "figures 2d", "shape3d": "figures 3d"},
    "gl-es": {"term": "termos", "shape2d": "figuras 2d", "shape3d": "figuras 3d"},
    "eu-es": {"term": "terminoak", "shape2d": "2d irudiak", "shape3d": "3d irudiak"},
    "sv-se": {"term": "begrepp", "shape2d": "2d former", "shape3d": "3d former"},
    "nb-no": {"term": "begreper", "shape2d": "2d former", "shape3d": "3d former"},
}
CATEGORY_NAME_TO_KEY = {
    lang: {name.strip().lower(): key for key, name in names.items()}
    for lang, names in CATEGORY_NAMES.items()
}


def resolve_category(raw, lang):
    if not raw:
        return None
    lang = lang.lower()
    lookup = CATEGORY_NAME_TO_KEY.get(lang) or CATEGORY_NAME_TO_KEY.get("en-us", {})
    return lookup.get(raw.strip().lower())


SHAPE_PHRASE_DIALOG = {
    "rectangle": "quiz_question_rectangle",
    "square": "quiz_question_square",
    "triangle": "quiz_question_triangle",
    "circle": "quiz_question_circle",
}

# Fixed, small, clean-number dimensions for teach mode's worked
# examples - not randomized, since a worked example should be easy
# to follow along with mentally, not a fresh random quiz question.
EXAMPLE_DIMS = {
    "rectangle": {"length": 5, "width": 3},
    "square": {"side": 4},
    "triangle": {"base": 6, "height": 4},
    "circle": {"radius": 4},
}
WORKED_EXAMPLE_DIALOG = {
    ("rectangle", "area"): "area_of_rectangle", ("rectangle", "perimeter"): "perimeter_of_rectangle",
    ("square", "area"): "area_of_square", ("square", "perimeter"): "perimeter_of_square",
    ("triangle", "area"): "area_of_triangle",
    ("circle", "area"): "area_of_circle", ("circle", "circumference"): "circumference_of_circle",
}


class QuizStopped(Exception):
    """Raised inside a quiz or lesson once "stop" was requested for its
    session, so the question loop ends instead of asking the next one."""


class QuizAbandoned(Exception):
    """Raised when a question gets no answer (silence, timeout or
    "cancel"), so the quiz ends instead of asking the next question.
    Nobody is there to answer it, and on ovos-workshop 7.x every
    unanswered get_response() holds one of ovos-core's bus threads."""


# How many silent listening windows get_response() allows before it
# gives up and returns None (it listens again in between, without
# repeating the question). ovos-workshop's default, -1, never gives up
# on 7.x, which stable/testing still ship (fixed in 9.x by
# ovos-workshop#514). 2 = one extra chance for a slow answer.
ASK_RETRIES = 2


def _session_id(message):
    try:
        return SessionManager.get(message).session_id
    except Exception:  # no usable session in the message
        return "default"


def stoppable(handler):
    """Marks an intent handler as stoppable: while it runs, can_stop()
    answers True for its session, and a stop for that session makes the
    next (or current) question end the handler quietly."""
    @functools.wraps(handler)
    def wrapper(self, message):
        sid = _session_id(message)
        state = self._stop_state()
        state["active"].add(sid)
        state["requested"].discard(sid)
        state["local"].sid = sid
        try:
            return handler(self, message)
        except QuizStopped:
            self.log.info(f"stopped in session {sid}")
        except QuizAbandoned:
            self.log.info(f"no answer, ending in session {sid}")
            self.speak_dialog("quiz_no_answer")
        finally:
            screen = self.__dict__.get("_screen")
            if screen is not None:
                screen.end()
            state["active"].discard(sid)
            state["requested"].discard(sid)
            state["local"].sid = None
    return wrapper


class GeometryPractice(OVOSSkill):


    # ------------------------------------------------------------------
    # Stop support (session-scoped)
    # ------------------------------------------------------------------

    def _stop_state(self):
        state = self.__dict__.get("_stop_state_data")
        if state is None:
            state = {"active": set(), "requested": set(), "local": threading.local()}
            self.__dict__["_stop_state_data"] = state
        return state

    def _raise_if_stopped(self):
        state = self._stop_state()
        sid = getattr(state["local"], "sid", None)
        if sid is not None and sid in state["requested"]:
            raise QuizStopped()

    def _ask(self, *args, end_on_no_answer=True, **kwargs):
        """get_response() that ends the quiz/lesson once stop was
        requested - before asking, and after the (then aborted) wait.

        Listens at most ASK_RETRIES times for an answer, and when
        there is still none (or the user said "cancel"),
        ends the quiz via QuizAbandoned instead of asking the next
        question. end_on_no_answer=False is for prompts where silence
        means "go on" (continue_teaching_prompt)."""
        kwargs.setdefault("num_retries", ASK_RETRIES)
        self._raise_if_stopped()
        response = self.get_response(*args, **kwargs)
        self._raise_if_stopped()
        if response is None and end_on_no_answer:
            raise QuizAbandoned()
        return response

    def can_stop(self, message) -> bool:
        return _session_id(message) in self._stop_state()["active"]

    def stop_session(self, session) -> bool:
        state = self._stop_state()
        if session.session_id in state["active"]:
            state["requested"].add(session.session_id)
            # End a get_response() that is waiting right now. Setting the
            # response to None (what workshop does after a successful stop)
            # is not enough on ovos-workshop 7.x: the wait loop keeps going.
            # abort_question is the supported way on 7.x and 9.x alike.
            self.bus.emit(Message("mycroft.skills.abort_question",
                                  {"skill_id": self.skill_id},
                                  {"session": session.serialize(),
                                   "skill_id": self.skill_id}))
            # ovos-workshop 7.x: after the wait is aborted, get_response()
            # keeps polling its validated answer, which is still [] - so it
            # never returns. None is what workshop itself sets on "cancel".
            validated = getattr(self, "_OVOSSkill__validated_responses", None)
            if isinstance(validated, dict):
                validated[session.session_id] = None
            return True
        return False

    def initialize(self):
        self._taught_keys = []  # glossary keys taught this session, plus the sentinel "pythagorean"

    # ------------------------------------------------------------------
    # The screen (screen.py): the question's figure, the answer, the score.
    # Every picture is optional - without a screen the quiz is the same.
    # ------------------------------------------------------------------

    @property
    def screen(self):
        return self.__dict__.get("_screen") or QuizScreen()

    def _start_screen(self, total=None):
        self._screen = QuizScreen(self, total)
        return self._screen

    @staticmethod
    def _small_figure(key, x=78, y=98, scale=0.34):
        body = figure(key)
        if not body:
            return ""
        return f'<g transform="translate({x} {y}) scale({scale}) translate(-200 -190)">{body}</g>'

    def _definition_picture(self, term, choice_keys, picked=None, correct=None):
        """The term (with its figure, when it has one) and the three
        definitions to choose between."""
        fig = self._small_figure(term)
        name = term_name(term, self.lang)
        head = fig + (text(150, 108, name, 30, BLUE, "start", "bold") if fig
                      else text(200, 108, name, 32, BLUE, weight="bold"))
        options = [term_definition(k, self.lang) or "" for k in choice_keys]
        return head + choices(options, top=160, picked=picked, correct=correct, size=15)

    def _numeric_picture(self, shape, prop, dims, value=None, ok=None):
        """The shape with its measures, what is asked coloured blue, and
        once answered how it is worked out: "5 × 3 = 15"."""
        if shape == "pythagorean":
            hyp = "?" if value is None else value
            body = figure("right_triangle", dims, "hypotenuse", self.lang, hyp=hyp)
        else:
            body = figure(shape, dims, prop, self.lang)
        if value is None:
            return body + text(200, 375, "?", 40, BLUE, weight="bold")
        colour = GREEN if ok else WHITE
        return body + text(200, 375, equation(shape, prop, dims, value, self.lang), 30, colour, weight="bold")

    # ------------------------------------------------------------------
    # The questions
    # ------------------------------------------------------------------

    def _ask_and_grade_definition(self, key):
        term, choices_, correct_idx = generate_definition_question(key)
        letters = ["A", "B", "C"][:len(choices_)]
        options = "; ".join(
            f"{letter}: {term_definition(k, self.lang)}" for letter, k in zip(letters, choices_))
        self.screen.question(self._definition_picture(term, choices_))
        response = self._ask(dialog="quiz_question_definition", data={
            "term": term_name(term, self.lang), "options": options})
        if response is None:
            self.speak_dialog("quiz_no_answer")
            return False
        picked = None
        for letter in letters:
            if self.voc_match(response, f"choice_{letter.lower()}"):
                picked = letter
                break
        correct_letter = letters[correct_idx]
        ok = picked == correct_letter
        self.screen.answered(self._definition_picture(
            term, choices_, letters.index(picked) if picked else None, correct_idx), ok)
        if ok:
            self.speak_dialog("quiz_correct", wait=True)
            return True
        self.speak_dialog("quiz_incorrect_definition", {
            "letter": correct_letter, "term": term_name(term, self.lang),
            "definition": term_definition(term, self.lang)}, wait=True)
        return False

    def _ask_and_grade_area_perimeter(self, shape, prop, dims, correct_value, exact):
        dims_formatted = {k: format_number(v) for k, v in dims.items()}
        self.screen.question(self._numeric_picture(shape, prop, dims))
        response = self._ask(dialog=SHAPE_PHRASE_DIALOG[shape], data={
            **dims_formatted, "property": term_name(prop, self.lang)})
        if response is None:
            self.speak_dialog("quiz_no_answer")
            return False
        ok = grade_numeric_response(response, correct_value, exact, self.lang)
        self.screen.answered(self._numeric_picture(shape, prop, dims, correct_value, ok), ok)
        if ok:
            self.speak_dialog("quiz_correct", wait=True)
            return True
        self.speak_dialog("quiz_incorrect_numeric", {"answer": format_number(correct_value)}, wait=True)
        return False

    def _ask_and_grade_pythagoras(self, leg_a, leg_b, hyp, exact):
        dims = {"leg_a": leg_a, "leg_b": leg_b}
        self.screen.question(self._numeric_picture("pythagorean", None, dims))
        response = self._ask(dialog="quiz_question_pythagoras", data={
            "leg_a": format_number(leg_a), "leg_b": format_number(leg_b)})
        if response is None:
            self.speak_dialog("quiz_no_answer")
            return False
        ok = grade_numeric_response(response, hyp, exact, self.lang)
        self.screen.answered(self._numeric_picture("pythagorean", None, dims, hyp, ok), ok)
        if ok:
            self.speak_dialog("quiz_correct", wait=True)
            return True
        self.speak_dialog("quiz_incorrect_numeric", {"answer": format_number(hyp)}, wait=True)
        return False

    def _shape_answer(self, response):
        """The glossary key named somewhere in an answer ("it's a rhombus",
        "en rombe"): the longest run of words that is a known name."""
        words = (response or "").lower().replace("?", "").replace(".", "").split()
        for size in range(len(words), 0, -1):
            for i in range(len(words) - size + 1):
                key = resolve_term(" ".join(words[i:i + size]), self.lang)
                if key:
                    return key
        return None

    def _figure_picture(self, key, answer=None, ok=None):
        body = figure(key)
        if answer is None:
            return body + text(200, 375, "?", 40, BLUE, weight="bold")
        return body + text(200, 375, term_name(key, self.lang), 30, GREEN if ok else WHITE, weight="bold")

    def _ask_and_grade_figure(self, key):
        """A figure on the screen: what is it called?"""
        self.screen.question(self._figure_picture(key))
        response = self._ask(dialog="quiz_question_figure")
        if response is None:
            self.speak_dialog("quiz_no_answer")
            return False
        answer = self._shape_answer(response)
        ok = answer == key
        self.screen.answered(self._figure_picture(key, answer, ok), ok)
        if ok:
            self.speak_dialog("quiz_correct", wait=True)
            return True
        self.speak_dialog("quiz_incorrect_figure", {"shape": term_name(key, self.lang)}, wait=True)
        return False

    def _finish(self, correct_count, total):
        self.screen.finish(correct_count, total)
        self.speak_dialog("quiz_finished", {"correct": correct_count, "total": total})

    @intent_handler("quiz_terms.intent")
    @stoppable
    def handle_quiz_terms(self, message):
        self._start_screen(NUM_QUIZ_QUESTIONS)
        correct_count = 0
        for _ in range(NUM_QUIZ_QUESTIONS):
            if self._ask_and_grade_definition(None):
                correct_count += 1
        self._finish(correct_count, NUM_QUIZ_QUESTIONS)

    @intent_handler("quiz_area_perimeter.intent")
    @stoppable
    def handle_quiz_area_perimeter(self, message):
        self._start_screen(NUM_QUIZ_QUESTIONS)
        correct_count = 0
        for _ in range(NUM_QUIZ_QUESTIONS):
            shape, prop, dims, value, exact = generate_area_perimeter_question()
            if self._ask_and_grade_area_perimeter(shape, prop, dims, value, exact):
                correct_count += 1
        self._finish(correct_count, NUM_QUIZ_QUESTIONS)

    @intent_handler("quiz_pythagoras.intent")
    @stoppable
    def handle_quiz_pythagoras(self, message):
        self._start_screen(NUM_QUIZ_QUESTIONS)
        correct_count = 0
        for _ in range(NUM_QUIZ_QUESTIONS):
            leg_a, leg_b, hyp, exact = generate_pythagoras_question()
            if self._ask_and_grade_pythagoras(leg_a, leg_b, hyp, exact):
                correct_count += 1
        self._finish(correct_count, NUM_QUIZ_QUESTIONS)

    @intent_handler("quiz_figures.intent")
    @stoppable
    def handle_quiz_figures(self, message):
        """Only with a screen: a shape is shown, and you say its name."""
        screen = self._start_screen(NUM_QUIZ_QUESTIONS)
        if not screen.on:
            self.speak_dialog("needs_screen")
            return
        correct_count = 0
        for key in generate_figure_questions(NUM_QUIZ_QUESTIONS):
            if self._ask_and_grade_figure(key):
                correct_count += 1
        self._finish(correct_count, NUM_QUIZ_QUESTIONS)


    # ------------------------------------------------------------------
    # Teach-then-practice (see README "Teach-then-practice" and
    # ovos-skill-math-practice issue #1 for the shared pattern)
    # ------------------------------------------------------------------

    @staticmethod
    def _example_value(shape, prop):
        dims = EXAMPLE_DIMS[shape]
        if shape == "rectangle":
            return rectangle_area(**dims) if prop == "area" else rectangle_perimeter(**dims)
        if shape == "square":
            return square_area(**dims) if prop == "area" else square_perimeter(**dims)
        if shape == "triangle":
            return triangle_area(**dims)
        return circle_area(**dims) if prop == "area" else circle_circumference(**dims)

    def _worked_example_text(self, shape, prop):
        """Reuses ovos-skill-geometry's own answer-dialog WORDING
        (duplicated into this repo's locale/, same as
        ovos-skill-geography-practice's about_country.dialog copy) as
        the worked example - it already says exactly what a worked
        example should ('the area of a rectangle with length 5 and
        width 3 is 15'), no separate example-phrasing needed."""
        dims = EXAMPLE_DIMS[shape]
        value = self._example_value(shape, prop)
        data = {k: format_number(v) for k, v in dims.items()}
        data[prop] = format_number(value)
        dialog_name = WORKED_EXAMPLE_DIALOG[(shape, prop)]
        return self.resources.load_dialog_file(dialog_name, data)[0]

    def _teach_picture(self, key, number=None, total=None):
        """What is being taught: its name on top, its figure - for a shape
        with formulas drawn with the worked example's measures - and the
        worked examples in numbers underneath."""
        props = FORMULA_PROPERTIES.get(key, []) if key in EXAMPLE_DIMS else []
        if key == "_pythagorean":
            body = figure("pythagorean", {"leg_a": 3, "leg_b": 4}, lang=self.lang, hyp=5)
            lines = ["9 + 16 = 25"]
            head = text(200, 44, "a² + b² = c²", 34, BLUE, weight="bold")
        else:
            dims = EXAMPLE_DIMS.get(key) if props else None
            body = figure(key, dims, props[0] if props else None, self.lang)
            lines = [equation(key, prop, EXAMPLE_DIMS[key], self._example_value(key, prop), self.lang)
                     for prop in props]
            head = text(200, 44, term_name(key, self.lang), 34, BLUE, weight="bold")
        scale = 0.78 if lines else 0.9
        out = head + f'<g transform="translate(200 {200 if lines else 215}) scale({scale}) translate(-200 -190)">{body}</g>'
        for i, ln in enumerate(lines[-2:]):
            out += text(200, 360 + i * 32 - (16 if len(lines) == 1 else 0), ln, 26, WHITE)
        if number and total and total > 1:
            out += text(16, 30, f"{number}/{total}", 20, "#888", "start")
        return out

    def _teach_terms(self, keys):
        self._taught_keys = []
        for idx, key in enumerate(keys):
            parts = [self.resources.load_dialog_file("teach_definition", {
                "term": term_name(key, self.lang), "definition": term_definition(key, self.lang)})[0]]
            for prop in FORMULA_PROPERTIES.get(key, []):
                formula = formula_words(f"{key}_{prop}", self.lang)
                parts.append(self.resources.load_dialog_file("teach_formula", {
                    "shape": term_name(key, self.lang), "property": term_name(prop, self.lang),
                    "formula": formula})[0])
                parts.append(self._worked_example_text(key, prop))
            rendered = " ".join(parts)
            self.screen.show(self._teach_picture(key, idx + 1, len(keys)), dots=False)
            self.speak(rendered, wait=True)
            self._taught_keys.append(key)

            if idx == len(keys) - 1:
                break
            response = self._ask(dialog="continue_teaching_prompt", end_on_no_answer=False)
            if response and self.voc_match(response, "repeat"):
                self.speak(rendered, wait=True)

        self.speak_dialog("teaching_finished", {"count": len(self._taught_keys)}, wait=True)

    @intent_handler("teach_me.intent")
    @stoppable
    def handle_teach_me(self, message):
        category_raw = message.data.get("category")
        category = resolve_category(category_raw, self.lang)
        if category is None:
            self.speak_dialog("category_not_understood", {"category": category_raw or ""})
            return
        keys = [k for k, cat in GLOSSARY.items() if cat == category]
        self._start_screen()
        self._teach_terms(keys)

    @intent_handler("teach_pythagoras.intent")
    @stoppable
    def handle_teach_pythagoras(self, message):
        formula = formula_words("pythagorean", self.lang)
        a, b, c = 3, 4, 5
        example = self.resources.load_dialog_file("teach_example_pythagoras", {
            "leg_a": a, "leg_b": b, "hypotenuse": c})[0]
        rendered = self.resources.load_dialog_file("teach_pythagoras", {"formula": formula})[0] + " " + example
        self._start_screen().show(self._teach_picture("_pythagorean"), dots=False)
        self.speak(rendered, wait=True)
        self._taught_keys = ["_pythagorean"]
        self.speak_dialog("teaching_finished", {"count": 1}, wait=True)

    @intent_handler("quiz_taught.intent")
    @stoppable
    def handle_quiz_taught(self, message):
        """For each taught key: the Pythagoras sentinel always gets a
        Pythagoras question; a shape with formulas gets a 50/50 mix
        of a definition question or a numeric formula question (a
        random one of its supported properties); anything else
        (a term with no formula) always gets a definition question."""
        if not self._taught_keys:
            self.speak_dialog("nothing_taught_yet")
            return
        correct_count = 0
        total = len(self._taught_keys)
        self._start_screen(total)
        for key in self._taught_keys:
            if key == "_pythagorean":
                leg_a, leg_b, hyp, exact = generate_pythagoras_question()
                ok = self._ask_and_grade_pythagoras(leg_a, leg_b, hyp, exact)
            elif key in FORMULA_PROPERTIES and random.random() < 0.5:
                prop = random.choice(FORMULA_PROPERTIES[key])
                # generate dims/value for this SPECIFIC taught shape+prop
                # (not generate_area_perimeter_question(), which picks a
                # random shape - we already know which shape was taught)
                if key == "rectangle":
                    dims = {"length": random.randint(2, 20), "width": random.randint(2, 20)}
                    value = rectangle_area(**dims) if prop == "area" else rectangle_perimeter(**dims)
                    exact = True
                elif key == "square":
                    dims = {"side": random.randint(2, 20)}
                    value = square_area(**dims) if prop == "area" else square_perimeter(**dims)
                    exact = True
                elif key == "triangle":
                    dims = {"base": random.randint(2, 20), "height": random.randint(2, 20)}
                    value = triangle_area(**dims)
                    exact = True
                else:  # circle
                    dims = {"radius": random.randint(2, 15)}
                    value = circle_area(**dims) if prop == "area" else circle_circumference(**dims)
                    exact = False
                ok = self._ask_and_grade_area_perimeter(key, prop, dims, value, exact)
            else:
                ok = self._ask_and_grade_definition(key)
            if ok:
                correct_count += 1
        self._finish(correct_count, total)
