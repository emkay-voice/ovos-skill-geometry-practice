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

"""The skill's texts in Emkay's further languages - Italian, Dutch,
Portuguese (Brazil and Portugal), Catalan, Galician and Basque - written
into locale/ next to the five the skill was made with.

    python tools/translations.py [path to ovos-skill-geometry]

The worked-example dialogs (area_of_rectangle.dialog ...) are ovos-skill-
geometry's own wording, copied from its locale/ (see DEVELOPMENT.md).
Machine-assisted translations: corrections are welcome, here or through
OVOS Translate.
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "locale"
WORKED = ["area_of_circle", "area_of_rectangle", "area_of_square", "area_of_triangle",
          "circumference_of_circle", "perimeter_of_rectangle", "perimeter_of_square"]

T = {}
T["it-IT"] = {
    "category_not_understood.dialog": ["non conosco una categoria chiamata {category} - prova termini, figure 2d o figure 3d"],
    "choice_a.voc": ["a", "opzione a", "risposta a", "lettera a"],
    "choice_b.voc": ["b", "bi", "opzione b", "risposta b", "lettera b"],
    "choice_c.voc": ["c", "ci", "opzione c", "risposta c", "lettera c"],
    "continue_teaching_prompt.dialog": ["di' ripeti per sentirlo di nuovo, o di' qualsiasi altra cosa per continuare"],
    "needs_screen.dialog": ["quel quiz ha bisogno di uno schermo per mostrare le figure, e qui non ce l'ho. Prova invece il quiz sui termini di geometria."],
    "nothing_taught_yet.dialog": ["non ti ho ancora insegnato niente in questa sessione - prova prima insegnami i termini"],
    "quiz_area_perimeter.intent": ["fammi un quiz su area e perimetro", "interrogami su area e perimetro"],
    "quiz_correct.dialog": ["esatto", "giusto"],
    "quiz_figures.intent": ["fammi un quiz sulle figure", "mostrami delle figure e fammele nominare", "quiz delle figure"],
    "quiz_finished.dialog": ["hai fatto {correct} su {total}"],
    "quiz_incorrect_definition.dialog": ["non proprio - la risposta giusta era la {letter}: {term} è {definition}"],
    "quiz_incorrect_figure.dialog": ["non proprio, la risposta giusta è {shape}", "no, questa figura si chiama {shape}"],
    "quiz_incorrect_numeric.dialog": ["non ho capito bene quel numero, la risposta giusta era {answer}"],
    "quiz_no_answer.dialog": ["non ho sentito una risposta"],
    "quiz_pythagoras.intent": ["fammi un quiz su pitagora", "interrogami sul teorema di pitagora"],
    "quiz_question_circle.dialog": ["per un cerchio con raggio {radius}, quanto vale {property}"],
    "quiz_question_definition.dialog": ["quale di queste è la definizione di {term}? {options}"],
    "quiz_question_figure.dialog": ["come si chiama questa figura?", "qual è il nome di questa forma?"],
    "quiz_question_pythagoras.dialog": ["un triangolo rettangolo ha cateti {leg_a} e {leg_b} - quanto è l'ipotenusa"],
    "quiz_question_rectangle.dialog": ["per un rettangolo con lunghezza {length} e larghezza {width}, quanto vale {property}"],
    "quiz_question_square.dialog": ["per un quadrato con lato {side}, quanto vale {property}"],
    "quiz_question_triangle.dialog": ["per un triangolo con base {base} e altezza {height}, quanto vale {property}"],
    "quiz_taught.intent": ["interrogami su quello che mi hai insegnato", "fammi un quiz su quello che ho appena imparato"],
    "quiz_terms.intent": ["fammi un quiz sui termini di geometria", "interrogami sulle forme"],
    "repeat.voc": ["ripeti", "ancora", "dillo di nuovo", "un'altra volta"],
    "teach_definition.dialog": ["{term}: {definition}"],
    "teach_example_pythagoras.dialog": ["per esempio, un triangolo rettangolo con cateti {leg_a} e {leg_b} ha un'ipotenusa di {hypotenuse}"],
    "teach_formula.dialog": ["{property} di un {shape} è {formula}"],
    "teaching_finished.dialog": ["sono {count} cose - di' interrogami su quello che mi hai insegnato per esercitarti"],
    "teach_me.intent": ["insegnami i {category}", "insegnami le {category}", "insegnami la geometria {category}"],
    "teach_pythagoras.dialog": ["il teorema di pitagora dice che {formula}"],
    "teach_pythagoras.intent": ["insegnami il teorema di pitagora", "spiegami pitagora"],
    "_categories": {"term": "termini", "shape2d": "figure 2d", "shape3d": "figure 3d"},
    "_skill": {"name": "Esercizi di geometria",
               "description": "Esercizi di geometria - quiz e lezioni su termini, formule e teorema di Pitagora, con le figure sullo schermo. Completamente offline.",
               "examples": ["fammi un quiz sui termini di geometria", "fammi un quiz su area e perimetro",
                            "fammi un quiz su pitagora", "fammi un quiz sulle figure", "insegnami i termini"]},
}
T["nl-NL"] = {
    "category_not_understood.dialog": ["ik ken geen categorie die {category} heet - probeer begrippen, 2d figuren of 3d figuren"],
    "choice_a.voc": ["a", "optie a", "antwoord a", "letter a"],
    "choice_b.voc": ["b", "bee", "optie b", "antwoord b", "letter b"],
    "choice_c.voc": ["c", "cee", "optie c", "antwoord c", "letter c"],
    "continue_teaching_prompt.dialog": ["zeg herhaal om het nog eens te horen, of zeg iets anders om verder te gaan"],
    "needs_screen.dialog": ["voor die quiz heb ik een scherm nodig om de figuren te laten zien, en dat heb ik hier niet. Probeer de quiz over meetkundige begrippen."],
    "nothing_taught_yet.dialog": ["ik heb je deze keer nog niets geleerd - probeer eerst leer me begrippen"],
    "quiz_area_perimeter.intent": ["overhoor me over oppervlakte en omtrek", "quiz me over oppervlakte en omtrek"],
    "quiz_correct.dialog": ["dat klopt", "goed zo"],
    "quiz_figures.intent": ["quiz me over figuren", "laat me figuren zien en laat me ze benoemen", "figurenquiz"],
    "quiz_finished.dialog": ["je had er {correct} van de {total} goed"],
    "quiz_incorrect_definition.dialog": ["niet helemaal - het goede antwoord was {letter}: {term} is {definition}"],
    "quiz_incorrect_figure.dialog": ["niet helemaal, het goede antwoord is {shape}", "nee, deze figuur heet {shape}"],
    "quiz_incorrect_numeric.dialog": ["dat getal heb ik niet goed verstaan, het goede antwoord was {answer}"],
    "quiz_no_answer.dialog": ["ik hoorde geen antwoord"],
    "quiz_pythagoras.intent": ["overhoor me over pythagoras", "quiz me over de stelling van pythagoras"],
    "quiz_question_circle.dialog": ["wat is bij een cirkel met straal {radius} de {property}"],
    "quiz_question_definition.dialog": ["welke van deze is de definitie van {term}? {options}"],
    "quiz_question_figure.dialog": ["hoe heet deze figuur?", "wat is de naam van deze vorm?"],
    "quiz_question_pythagoras.dialog": ["een rechthoekige driehoek heeft rechthoekszijden {leg_a} en {leg_b} - hoe lang is de schuine zijde"],
    "quiz_question_rectangle.dialog": ["wat is bij een rechthoek met lengte {length} en breedte {width} de {property}"],
    "quiz_question_square.dialog": ["wat is bij een vierkant met zijde {side} de {property}"],
    "quiz_question_triangle.dialog": ["wat is bij een driehoek met basis {base} en hoogte {height} de {property}"],
    "quiz_taught.intent": ["overhoor me over wat je me geleerd hebt", "quiz me over wat ik net geleerd heb"],
    "quiz_terms.intent": ["overhoor me over meetkundige begrippen", "quiz me over vormen"],
    "repeat.voc": ["herhaal", "nog eens", "zeg dat nog eens", "nog een keer"],
    "teach_definition.dialog": ["{term}: {definition}"],
    "teach_example_pythagoras.dialog": ["een rechthoekige driehoek met rechthoekszijden {leg_a} en {leg_b} heeft bijvoorbeeld een schuine zijde van {hypotenuse}"],
    "teach_formula.dialog": ["de {property} van een {shape} is {formula}"],
    "teaching_finished.dialog": ["dat waren er {count} - zeg overhoor me over wat je me geleerd hebt om te oefenen"],
    "teach_me.intent": ["leer me {category}", "leer me over {category}"],
    "teach_pythagoras.dialog": ["de stelling van pythagoras zegt dat {formula}"],
    "teach_pythagoras.intent": ["leer me de stelling van pythagoras", "leer me over pythagoras"],
    "_categories": {"term": "begrippen", "shape2d": "2d figuren", "shape3d": "3d figuren"},
    "_skill": {"name": "Meetkunde oefenen",
               "description": "Meetkunde oefenen - quizzen en lessen over begrippen, formules en de stelling van Pythagoras, met de figuren op het scherm. Volledig offline.",
               "examples": ["overhoor me over meetkundige begrippen", "overhoor me over oppervlakte en omtrek",
                            "overhoor me over pythagoras", "quiz me over figuren", "leer me begrippen"]},
}
_PT = {
    "category_not_understood.dialog": ["não conheço nenhuma categoria chamada {category} - experimenta termos, figuras 2d ou figuras 3d"],
    "choice_a.voc": ["a", "opção a", "resposta a", "letra a"],
    "choice_b.voc": ["b", "bê", "opção b", "resposta b", "letra b"],
    "choice_c.voc": ["c", "cê", "opção c", "resposta c", "letra c"],
    "continue_teaching_prompt.dialog": ["diz repetir para ouvir outra vez, ou diz outra coisa qualquer para continuar"],
    "needs_screen.dialog": ["esse quiz precisa de um ecrã para mostrar as figuras, e aqui não tenho nenhum. Experimenta antes o quiz de termos de geometria."],
    "nothing_taught_yet.dialog": ["ainda não te ensinei nada nesta sessão - experimenta primeiro ensina-me termos"],
    "quiz_area_perimeter.intent": ["faz-me um quiz de área e perímetro", "pergunta-me sobre área e perímetro"],
    "quiz_correct.dialog": ["está certo", "correto"],
    "quiz_figures.intent": ["faz-me um quiz de figuras", "mostra-me figuras e deixa-me dizer o nome", "quiz de figuras"],
    "quiz_finished.dialog": ["acertaste {correct} de {total}"],
    "quiz_incorrect_definition.dialog": ["não exatamente - a resposta certa era a {letter}: {term} é {definition}"],
    "quiz_incorrect_figure.dialog": ["não exatamente, a resposta certa é {shape}", "não, esta figura chama-se {shape}"],
    "quiz_incorrect_numeric.dialog": ["não percebi bem esse número, a resposta certa era {answer}"],
    "quiz_no_answer.dialog": ["não ouvi nenhuma resposta"],
    "quiz_pythagoras.intent": ["faz-me um quiz de pitágoras", "pergunta-me sobre o teorema de pitágoras"],
    "quiz_question_circle.dialog": ["num círculo com raio {radius}, quanto vale {property}"],
    "quiz_question_definition.dialog": ["qual destas é a definição de {term}? {options}"],
    "quiz_question_figure.dialog": ["como se chama esta figura?", "qual é o nome desta forma?"],
    "quiz_question_pythagoras.dialog": ["um triângulo retângulo tem catetos {leg_a} e {leg_b} - quanto mede a hipotenusa"],
    "quiz_question_rectangle.dialog": ["num retângulo com comprimento {length} e largura {width}, quanto vale {property}"],
    "quiz_question_square.dialog": ["num quadrado com lado {side}, quanto vale {property}"],
    "quiz_question_triangle.dialog": ["num triângulo com base {base} e altura {height}, quanto vale {property}"],
    "quiz_taught.intent": ["pergunta-me sobre o que me ensinaste", "faz-me um quiz sobre o que acabei de aprender"],
    "quiz_terms.intent": ["faz-me um quiz de termos de geometria", "pergunta-me sobre formas"],
    "repeat.voc": ["repetir", "repete", "outra vez", "mais uma vez"],
    "teach_definition.dialog": ["{term}: {definition}"],
    "teach_example_pythagoras.dialog": ["por exemplo, um triângulo retângulo com catetos {leg_a} e {leg_b} tem uma hipotenusa de {hypotenuse}"],
    "teach_formula.dialog": ["{property} de um {shape} é {formula}"],
    "teaching_finished.dialog": ["foram {count} coisas - diz pergunta-me sobre o que me ensinaste para praticar"],
    "teach_me.intent": ["ensina-me {category}", "ensina-me sobre {category}"],
    "teach_pythagoras.dialog": ["o teorema de pitágoras diz que {formula}"],
    "teach_pythagoras.intent": ["ensina-me o teorema de pitágoras", "ensina-me sobre pitágoras"],
    "_categories": {"term": "termos", "shape2d": "figuras 2d", "shape3d": "figuras 3d"},
}
T["pt-PT"] = dict(_PT, _skill={
    "name": "Prática de geometria",
    "description": "Prática de geometria - quizzes e lições sobre termos, fórmulas e o teorema de Pitágoras, com as figuras no ecrã. Totalmente offline.",
    "examples": ["faz-me um quiz de termos de geometria", "faz-me um quiz de área e perímetro",
                 "faz-me um quiz de pitágoras", "faz-me um quiz de figuras", "ensina-me termos"]})
T["pt-BR"] = dict(_PT, **{
    "category_not_understood.dialog": ["não conheço nenhuma categoria chamada {category} - tente termos, figuras 2d ou figuras 3d"],
    "continue_teaching_prompt.dialog": ["diga repetir para ouvir de novo, ou diga qualquer outra coisa para continuar"],
    "needs_screen.dialog": ["esse quiz precisa de uma tela para mostrar as figuras, e aqui não tenho nenhuma. Tente o quiz de termos de geometria."],
    "nothing_taught_yet.dialog": ["ainda não te ensinei nada nesta sessão - tente primeiro me ensine termos"],
    "quiz_area_perimeter.intent": ["me faça um quiz de área e perímetro", "me pergunte sobre área e perímetro"],
    "quiz_figures.intent": ["me faça um quiz de figuras", "me mostre figuras e me deixe dizer o nome", "quiz de figuras"],
    "quiz_finished.dialog": ["você acertou {correct} de {total}"],
    "quiz_incorrect_numeric.dialog": ["não entendi bem esse número, a resposta certa era {answer}"],
    "quiz_pythagoras.intent": ["me faça um quiz de pitágoras", "me pergunte sobre o teorema de pitágoras"],
    "quiz_taught.intent": ["me pergunte sobre o que você me ensinou", "me faça um quiz sobre o que acabei de aprender"],
    "quiz_terms.intent": ["me faça um quiz de termos de geometria", "me pergunte sobre formas"],
    "repeat.voc": ["repetir", "repete", "de novo", "mais uma vez"],
    "teaching_finished.dialog": ["foram {count} coisas - diga me pergunte sobre o que você me ensinou para praticar"],
    "teach_me.intent": ["me ensine {category}", "me ensine sobre {category}"],
    "teach_pythagoras.intent": ["me ensine o teorema de pitágoras", "me ensine sobre pitágoras"],
    "_skill": {"name": "Prática de geometria",
               "description": "Prática de geometria - quizzes e lições sobre termos, fórmulas e o teorema de Pitágoras, com as figuras na tela. Totalmente offline.",
               "examples": ["me faça um quiz de termos de geometria", "me faça um quiz de área e perímetro",
                            "me faça um quiz de pitágoras", "me faça um quiz de figuras", "me ensine termos"]}})
T["ca-ES"] = {
    "category_not_understood.dialog": ["no conec cap categoria que es digui {category} - prova termes, figures 2d o figures 3d"],
    "choice_a.voc": ["a", "opció a", "resposta a", "lletra a"],
    "choice_b.voc": ["b", "be", "opció b", "resposta b", "lletra b"],
    "choice_c.voc": ["c", "ce", "opció c", "resposta c", "lletra c"],
    "continue_teaching_prompt.dialog": ["digues repeteix per sentir-ho una altra vegada, o digues qualsevol altra cosa per continuar"],
    "needs_screen.dialog": ["aquest qüestionari necessita una pantalla per mostrar les figures, i aquí no en tinc. Prova millor el qüestionari de termes de geometria."],
    "nothing_taught_yet.dialog": ["encara no t'he ensenyat res en aquesta sessió - prova primer ensenya'm termes"],
    "quiz_area_perimeter.intent": ["fes-me un qüestionari d'àrea i perímetre", "pregunta'm sobre àrea i perímetre"],
    "quiz_correct.dialog": ["correcte", "molt bé"],
    "quiz_figures.intent": ["fes-me un qüestionari de figures", "ensenya'm figures i deixa'm dir-ne el nom", "qüestionari de figures"],
    "quiz_finished.dialog": ["n'has encertat {correct} de {total}"],
    "quiz_incorrect_definition.dialog": ["no ben bé - la resposta correcta era la {letter}: {term} és {definition}"],
    "quiz_incorrect_figure.dialog": ["no ben bé, la resposta correcta és {shape}", "no, aquesta figura es diu {shape}"],
    "quiz_incorrect_numeric.dialog": ["no he entès bé aquest número, la resposta correcta era {answer}"],
    "quiz_no_answer.dialog": ["no he sentit cap resposta"],
    "quiz_pythagoras.intent": ["fes-me un qüestionari de pitàgores", "pregunta'm sobre el teorema de pitàgores"],
    "quiz_question_circle.dialog": ["en un cercle de radi {radius}, quant val {property}"],
    "quiz_question_definition.dialog": ["quina d'aquestes és la definició de {term}? {options}"],
    "quiz_question_figure.dialog": ["com es diu aquesta figura?", "quin és el nom d'aquesta forma?"],
    "quiz_question_pythagoras.dialog": ["un triangle rectangle té catets {leg_a} i {leg_b} - quant fa la hipotenusa"],
    "quiz_question_rectangle.dialog": ["en un rectangle de llargada {length} i amplada {width}, quant val {property}"],
    "quiz_question_square.dialog": ["en un quadrat de costat {side}, quant val {property}"],
    "quiz_question_triangle.dialog": ["en un triangle de base {base} i altura {height}, quant val {property}"],
    "quiz_taught.intent": ["pregunta'm sobre el que m'has ensenyat", "fes-me un qüestionari del que acabo d'aprendre"],
    "quiz_terms.intent": ["fes-me un qüestionari de termes de geometria", "pregunta'm sobre formes"],
    "repeat.voc": ["repeteix", "una altra vegada", "torna-ho a dir"],
    "teach_definition.dialog": ["{term}: {definition}"],
    "teach_example_pythagoras.dialog": ["per exemple, un triangle rectangle amb catets {leg_a} i {leg_b} té una hipotenusa de {hypotenuse}"],
    "teach_formula.dialog": ["{property} d'un {shape} és {formula}"],
    "teaching_finished.dialog": ["han estat {count} coses - digues pregunta'm sobre el que m'has ensenyat per practicar"],
    "teach_me.intent": ["ensenya'm {category}", "ensenya'm sobre {category}"],
    "teach_pythagoras.dialog": ["el teorema de pitàgores diu que {formula}"],
    "teach_pythagoras.intent": ["ensenya'm el teorema de pitàgores", "ensenya'm pitàgores"],
    "_categories": {"term": "termes", "shape2d": "figures 2d", "shape3d": "figures 3d"},
    "_skill": {"name": "Pràctica de geometria",
               "description": "Pràctica de geometria - qüestionaris i lliçons sobre termes, fórmules i el teorema de Pitàgores, amb les figures a la pantalla. Totalment fora de línia.",
               "examples": ["fes-me un qüestionari de termes de geometria", "fes-me un qüestionari d'àrea i perímetre",
                            "fes-me un qüestionari de pitàgores", "fes-me un qüestionari de figures", "ensenya'm termes"]},
}
T["gl-ES"] = {
    "category_not_understood.dialog": ["non coñezo ningunha categoría chamada {category} - proba termos, figuras 2d ou figuras 3d"],
    "choice_a.voc": ["a", "opción a", "resposta a", "letra a"],
    "choice_b.voc": ["b", "be", "opción b", "resposta b", "letra b"],
    "choice_c.voc": ["c", "ce", "opción c", "resposta c", "letra c"],
    "continue_teaching_prompt.dialog": ["di repite para escoitalo outra vez, ou di calquera outra cousa para continuar"],
    "needs_screen.dialog": ["ese cuestionario precisa unha pantalla para amosar as figuras, e aquí non teño ningunha. Proba mellor o cuestionario de termos de xeometría."],
    "nothing_taught_yet.dialog": ["aínda non che ensinei nada nesta sesión - proba primeiro ensíname termos"],
    "quiz_area_perimeter.intent": ["faime un cuestionario de área e perímetro", "pregúntame sobre área e perímetro"],
    "quiz_correct.dialog": ["correcto", "moi ben"],
    "quiz_figures.intent": ["faime un cuestionario de figuras", "amósame figuras e déixame dicir o nome", "cuestionario de figuras"],
    "quiz_finished.dialog": ["acertaches {correct} de {total}"],
    "quiz_incorrect_definition.dialog": ["non exactamente - a resposta correcta era a {letter}: {term} é {definition}"],
    "quiz_incorrect_figure.dialog": ["non exactamente, a resposta correcta é {shape}", "non, esta figura chámase {shape}"],
    "quiz_incorrect_numeric.dialog": ["non entendín ben ese número, a resposta correcta era {answer}"],
    "quiz_no_answer.dialog": ["non escoitei ningunha resposta"],
    "quiz_pythagoras.intent": ["faime un cuestionario de pitágoras", "pregúntame sobre o teorema de pitágoras"],
    "quiz_question_circle.dialog": ["nun círculo de raio {radius}, canto vale {property}"],
    "quiz_question_definition.dialog": ["cal destas é a definición de {term}? {options}"],
    "quiz_question_figure.dialog": ["como se chama esta figura?", "cal é o nome desta forma?"],
    "quiz_question_pythagoras.dialog": ["un triángulo rectángulo ten catetos {leg_a} e {leg_b} - canto mide a hipotenusa"],
    "quiz_question_rectangle.dialog": ["nun rectángulo de longo {length} e ancho {width}, canto vale {property}"],
    "quiz_question_square.dialog": ["nun cadrado de lado {side}, canto vale {property}"],
    "quiz_question_triangle.dialog": ["nun triángulo de base {base} e altura {height}, canto vale {property}"],
    "quiz_taught.intent": ["pregúntame sobre o que me ensinaches", "faime un cuestionario do que acabo de aprender"],
    "quiz_terms.intent": ["faime un cuestionario de termos de xeometría", "pregúntame sobre formas"],
    "repeat.voc": ["repite", "outra vez", "dío outra vez"],
    "teach_definition.dialog": ["{term}: {definition}"],
    "teach_example_pythagoras.dialog": ["por exemplo, un triángulo rectángulo con catetos {leg_a} e {leg_b} ten unha hipotenusa de {hypotenuse}"],
    "teach_formula.dialog": ["{property} dun {shape} é {formula}"],
    "teaching_finished.dialog": ["foron {count} cousas - di pregúntame sobre o que me ensinaches para practicar"],
    "teach_me.intent": ["ensíname {category}", "ensíname sobre {category}"],
    "teach_pythagoras.dialog": ["o teorema de pitágoras di que {formula}"],
    "teach_pythagoras.intent": ["ensíname o teorema de pitágoras", "ensíname pitágoras"],
    "_categories": {"term": "termos", "shape2d": "figuras 2d", "shape3d": "figuras 3d"},
    "_skill": {"name": "Práctica de xeometría",
               "description": "Práctica de xeometría - cuestionarios e leccións sobre termos, fórmulas e o teorema de Pitágoras, coas figuras na pantalla. Totalmente sen conexión.",
               "examples": ["faime un cuestionario de termos de xeometría", "faime un cuestionario de área e perímetro",
                            "faime un cuestionario de pitágoras", "faime un cuestionario de figuras", "ensíname termos"]},
}
T["eu-ES"] = {
    "category_not_understood.dialog": ["ez dut ezagutzen izen hau duen kategoriarik: {category} - saiatu terminoak, 2d irudiak edo 3d irudiak"],
    "choice_a.voc": ["a", "a aukera", "a erantzuna"],
    "choice_b.voc": ["b", "be", "b aukera", "b erantzuna"],
    "choice_c.voc": ["c", "ze", "c aukera", "c erantzuna"],
    "continue_teaching_prompt.dialog": ["esan errepikatu berriro entzuteko, edo esan beste edozer jarraitzeko"],
    "needs_screen.dialog": ["galdetegi horrek pantaila bat behar du irudiak erakusteko, eta hemen ez daukat. Saiatu geometriako terminoen galdetegiarekin."],
    "nothing_taught_yet.dialog": ["oraindik ez dizut ezer irakatsi saio honetan - saiatu lehenik irakatsi terminoak"],
    "quiz_area_perimeter.intent": ["egin galdetegi bat azalerari eta perimetroari buruz", "galdetu azalerari eta perimetroari buruz"],
    "quiz_correct.dialog": ["zuzena da", "ondo"],
    "quiz_figures.intent": ["egin irudien galdetegi bat", "erakutsi irudiak eta utzi izena esaten", "irudien galdetegia"],
    "quiz_finished.dialog": ["{total} galderatatik {correct} asmatu dituzu"],
    "quiz_incorrect_definition.dialog": ["ez guztiz - erantzun zuzena {letter} zen: {term}, {definition}"],
    "quiz_incorrect_figure.dialog": ["ez guztiz, erantzun zuzena hau da: {shape}", "ez, irudi honen izena hau da: {shape}"],
    "quiz_incorrect_numeric.dialog": ["ez dut zenbaki hori ondo ulertu, erantzun zuzena {answer} zen"],
    "quiz_no_answer.dialog": ["ez dut erantzunik entzun"],
    "quiz_pythagoras.intent": ["egin pitagorasen galdetegi bat", "galdetu pitagorasen teoremari buruz"],
    "quiz_question_circle.dialog": ["{radius} erradioko zirkulu batean, zenbat da {property}"],
    "quiz_question_definition.dialog": ["hauetako zein da {term} hitzaren definizioa? {options}"],
    "quiz_question_figure.dialog": ["nola du izena irudi honek?", "zein da forma honen izena?"],
    "quiz_question_pythagoras.dialog": ["triangelu zuzen batek {leg_a} eta {leg_b} katetoak ditu - zenbat da hipotenusa"],
    "quiz_question_rectangle.dialog": ["{length} luzera eta {width} zabalera dituen laukizuzen batean, zenbat da {property}"],
    "quiz_question_square.dialog": ["{side} aldeko karratu batean, zenbat da {property}"],
    "quiz_question_triangle.dialog": ["{base} oinarri eta {height} altuera dituen triangelu batean, zenbat da {property}"],
    "quiz_taught.intent": ["galdetu irakatsi didazunari buruz", "egin galdetegi bat ikasi berri dudanari buruz"],
    "quiz_terms.intent": ["egin geometriako terminoen galdetegi bat", "galdetu formei buruz"],
    "repeat.voc": ["errepikatu", "berriro", "esan berriro"],
    "teach_definition.dialog": ["{term}: {definition}"],
    "teach_example_pythagoras.dialog": ["adibidez, {leg_a} eta {leg_b} katetoak dituen triangelu zuzen baten hipotenusa {hypotenuse} da"],
    "teach_formula.dialog": ["{shape}, {property}: {formula}"],
    "teaching_finished.dialog": ["{count} gauza izan dira - esan galdetu irakatsi didazunari buruz praktikatzeko"],
    "teach_me.intent": ["irakatsi {category}", "irakatsi {category} buruz"],
    "teach_pythagoras.dialog": ["pitagorasen teoremak dio {formula}"],
    "teach_pythagoras.intent": ["irakatsi pitagorasen teorema", "irakatsi pitagorasi buruz"],
    "_categories": {"term": "terminoak", "shape2d": "2d irudiak", "shape3d": "3d irudiak"},
    "_skill": {"name": "Geometria praktikatu",
               "description": "Geometria praktikatu - terminoen, formulen eta Pitagorasen teoremaren galdetegiak eta ikasgaiak, irudiak pantailan. Konexiorik gabe.",
               "examples": ["egin geometriako terminoen galdetegi bat", "egin pitagorasen galdetegi bat",
                            "egin irudien galdetegi bat", "irakatsi terminoak"]},
}


def main():
    geometry = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "ovos-skill-geometry"
    en = json.loads((LOCALE / "en-US" / "skill.json").read_text(encoding="utf-8"))
    for lang, files in T.items():
        folder = LOCALE / lang
        folder.mkdir(exist_ok=True)
        for name, lines in files.items():
            if not name.startswith("_"):
                (folder / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        for name in WORKED:
            shutil.copy(geometry / "locale" / lang / f"{name}.dialog", folder / f"{name}.dialog")
        meta = dict(en)
        meta.update(files["_skill"])
        (folder / "skill.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(lang, "done")


if __name__ == "__main__":
    main()
