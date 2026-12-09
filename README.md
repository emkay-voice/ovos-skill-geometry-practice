# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-skill-geometry-practice/main/icon.png' card_color='#8E24AA' width='50' height='50' style='vertical-align:bottom'/> Geometry Practice

Interactive geometry quizzes and teach-then-practice - glossary term
recognition, area/perimeter/circumference calculation, and
Pythagoras' theorem. Fully offline, available in all of Emkay's
languages: English, Danish, German, Spanish, French, Italian, Dutch,
Portuguese (Brazil and Portugal), Catalan, Galician and Basque.

It is made for [Emkay](https://github.com/emkay-voice/emkay), OpenVoiceOS in
the browser, and works on any [OpenVoiceOS](https://openvoiceos.org).

[![Build](https://github.com/emkay-voice/ovos-skill-geometry-practice/actions/workflows/publish.yml/badge.svg)](https://github.com/emkay-voice/ovos-skill-geometry-practice/actions/workflows/publish.yml)
[![PyPI version](https://img.shields.io/pypi/v/ovos-skill-geometry-practice.svg)](https://pypi.org/project/ovos-skill-geometry-practice/)

- [On a screen](#on-a-screen)
- [Depends on ovos-skill-geometry](#depends-on-ovos-skill-geometry)
- [Quiz](#quiz)
- [Teach-then-practice](#teach-then-practice)
- [A real tolerance-band, for the first time in this project family](#a-real-tolerance-band-for-the-first-time-in-this-project-family)
- [Usage](#usage)
- [Install](#install)
- [Development](#development)

## On a screen

On a device with a screen - Emkay, a Mark II, any OVOS with a GUI - the
quiz shows what it asks: the figure with its measures and what is asked
coloured blue, the three definitions to choose between, a dot per question
(green right, red wrong), the answer worked out in numbers ("7 × 4 = 28")
and the score at the end. Teaching shows every term or shape as it is
explained. Without a screen it is the same quiz by voice.

<p align="center"><img src="https://raw.githubusercontent.com/emkay-voice/ovos-skill-geometry-practice/main/docs/screens.svg" width="900" alt="Six quiz screens: a blue rectangle with sides 7 and 4 and a question mark; a right triangle with legs 6 and 8, hypotenuse 10 and the sum worked out; a definition question with the right answer green and the wrong pick red; a cylinder to name; Pythagoras' theorem with the squares on the sides; the score 4 / 5."></p>

One quiz needs the screen: `"quiz me on figures"` shows a shape (a
rhombus, a cone, a hexagon...) and you say what it is called.

The pictures are drawn by the skill (`screen.py`, and the figures from
ovos-skill-geometry's `figures.py`) and shown on OVOS' own image page, so
nothing is fetched. Turn them off with the `show_pictures` setting.

## Depends on ovos-skill-geometry

[ovos-skill-geometry](https://github.com/emkay-voice/ovos-skill-geometry)
is a utility skill providing the glossary, formulas, and computation
functions this package quizzes on - the same relationship
`ovos-skill-geography-practice` has with `ovos-skill-geography`.
Installing this skill pulls that one in too, so both the knowledge
intents ("what is a rhombus") and the quiz intents below end up
active.

## Quiz

- `"quiz me on geometry terms"` - 5 multiple-choice questions ("which
  of these is the definition of a rhombus? A: ..., B: ..., C: ...").
  Distractors are OTHER glossary entries' REAL definitions from the
  same category (a shape's wrong options are other shapes, not random
  terms) - never invented text.
- `"quiz me on area and perimeter"` - 5 numeric questions mixing
  rectangle/square/triangle (exact grading) and circle (real
  tolerance-band grading, since pi makes the answer irrational).
- `"quiz me on pythagoras"` - 5 hypotenuse questions mixing known
  Pythagorean triples (exact) and arbitrary legs (tolerance-band).
- `"quiz me on figures"` - only on a screen: 5 shapes shown one at a
  time, and you say what each is called ("it's a rhombus").

## Teach-then-practice

The shared pattern from
[ovos-skill-math-practice](https://github.com/emkay-voice/ovos-skill-math-practice)
(see its [issue #1](https://github.com/emkay-voice/ovos-skill-math-practice/issues/1)):

- `"teach me about terms"` / `"teach me about 2d shapes"` / `"teach
  me about 3d shapes"` - recites each entry's definition, and for
  rectangle/square/triangle/circle, also the formula in words plus a
  worked example ("the area of a rectangle is length times width -
  the area of a rectangle with length 5 and width 3 is 15"). Say
  "repeat" to hear one again.
- `"teach me pythagoras' theorem"` - the theorem plus a worked 3-4-5
  example.
- `"quiz me on what you taught me"` then quizzes ONLY on what was
  taught - a mix of definition-recognition and (where applicable)
  numeric formula questions.

## A real tolerance-band, for the first time in this project family

Every other `*-practice` skill (math, geography) constructs its quiz
problems so the answer is always EXACT - no tolerance needed at all.
Geometry can't always do that: circle area/circumference (uses pi)
and a Pythagorean hypotenuse from non-triple legs are genuinely
irrational numbers. This skill uses a real percentage-based
tolerance-band (`within_tolerance()`, 2%) for exactly those two
cases - and still constructs everything else exact (rectangle/
square/triangle area/perimeter, triple-based Pythagoras) rather than
defaulting to tolerance everywhere. See DEVELOPMENT.md for the full
reasoning and how it's distinct from the float-representation
"epsilon guard" the rest of the family already uses for decimals.

## Usage
```
"quiz me on geometry terms"
"quiz me on area and perimeter"
"quiz me on pythagoras"
"quiz me on figures"                 (needs a screen)
"teach me about terms"
"teach me pythagoras' theorem"
"quiz me on what you taught me"
"quiz mig i geometribegreber"        (Danish)
"lær mig om termer"                  (Danish)
"quiz mich zu geometriebegriffen"    (German)
"bring mir etwas über begriffe bei"  (German)
"interroge-moi sur les termes de géométrie"  (French)
"apprends-moi les termes"            (French)
"pregúntame sobre términos de geometría"  (Spanish)
"enséñame sobre términos"            (Spanish)
```

## Time to think

An answer is heard without the wake word (`answer_seconds`, 30 seconds),
however long you think – the listener's hybrid mode, through [ovos-patient-listening](https://github.com/emkay-voice/ovos-patient-listening). After a quiet while it says "take your time", then "are you
still there?".

## Install
```bash
pip install ovos-skill-geometry-practice
```

## Development

See [DEVELOPMENT.md](https://github.com/emkay-voice/ovos-skill-geometry-practice/blob/main/DEVELOPMENT.md).

## Category
**Education**

## Tags
#geometry #math #education #quiz #pythagoras

## License

Apache-2.0. Made by [emkay-voice](https://github.com/emkay-voice), maintained by Andreas Lorensen.
