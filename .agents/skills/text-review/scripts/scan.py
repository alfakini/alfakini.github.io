#!/usr/bin/env python3
"""Mechanical scan for the text-review skill. Python 3 standard library only.

Usage:
    scan.py FILE [--lang en|pt|both|auto] [--all]
    scan.py - < text            read the text from stdin

Two kinds of output:
  - house style: exact character and formatting checks. Fix every hit.
  - candidate patterns: phrase heuristics. Read each hit in context.
    Density and co-occurrence matter, a single hit rarely does.

Fenced code, inline code and URLs are ignored.
"""

import argparse
import re
import statistics
import sys
from collections import defaultdict

FLAGS = re.I | re.M

# ---------------------------------------------------------------- masking

FENCE = re.compile(r"^[ \t]*(`{3,}|~{3,})[^\n]*\n.*?^[ \t]*\1[ \t]*$", re.M | re.S)
INLINE_CODE = re.compile(r"`[^`\n]+`")
URL = re.compile(r"https?://[^\s)>\]]+|\]\([^)\s]+\)")
FRONTMATTER = re.compile(r"\A---[ \t]*\n.*?\n---[ \t]*\n", re.S)


def blank(text, pattern):
    """Replace matches with spaces so line and column numbers stay valid."""
    return pattern.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)


# ------------------------------------------------------------ house style

EMOJI = re.compile(
    "[\U0001f000-\U0001faff\u2600-\u27bf\u2b00-\u2bff\ufe0f]"
)

HOUSE = [
    ("em dash", re.compile("[\u2014\u2015]"),
     'use "," "." or "(...)", or restructure the sentence'),
    ("en dash", re.compile("\u2013"), 'use "-"'),
    ("curly quote or apostrophe",
     re.compile("[\u201c\u201d\u201e\u201f\u2018\u2019\u201a\u201b]"),
     "use straight \" and '"),
    ("punctuation inside closing quote",
     # an ellipsis before the closing quote belongs to the quotation
     re.compile("(?<!\\.\\.)[.,;:][\"\u201d](?=[\\s)\\]]|$)", re.M),
     "move the punctuation after the closing quote"),
    ("emoji or decorative symbol", EMOJI, "remove unless the author asked for emoji"),
]

# ---------------------------------------------------------------- residue

RESIDUE = [
    r"contentReference|oaicite|oai_citation|turn\d+(?:search|view|news|image|file)\d+",
    r"\[cite: ?\d+|\[span_\d+\]|start_span|end_span|grok_card|grok_render|attached_file|\[web:\d+\]|ppl-ai-file-upload|:::writing",
    r"attributableIndex|\u3010[^\u3011\n]{0,40}\u3011|[\ue000-\uf8ff]",
    r"utm_source=(?:chatgpt\.com|openai|copilot\.com)|referrer=grok\.com",
    r"\b(?:INSERT|PASTE|ADD|YOUR)_[A-Z_]+\b|\b20\d\d-(?:XX|xx)-(?:XX|xx)\b",
    r"example\.com/[\w-]+",
    r"\[(?:your|insert|add|describe|link to|name|date|company|author|brief|reason|"
    r"seu|sua|inserir|insira|adicione|adicionar|descreva|nome|data|empresa|autor)\b[^\]\n]*\](?!\()",
    r"\bas an? (?:AI|large) language model\b|\bas of my (?:last|latest) (?:knowledge|training)\b",
    r"\bcomo (?:um )?(?:grande )?modelo de linguagem\b|\baté (?:a )?minha última atualização\b",
]

# ------------------------------------------------------- candidate phrases

PATTERNS = {
    "en": [
        ("inflated significance", [
            r"\b(?:is|are|was|were|as) a testament\b|\btestament to\b",
            r"\bplay(?:s|ed|ing)? an? (?:crucial|pivotal|vital|significant|key|important|central) role\b",
            r"\b(?:pivotal|crucial|defining|watershed) moment\b|\b(?:key )?turning point\b",
            r"\b(?:underscor|highlight)(?:e|es|ed|ing|s)? (?:its|their|the) (?:importance|significance)\b",
            r"\breflect(?:s|ed|ing)? (?:a |the )?(?:broader|wider|growing)\b",
            r"\b(?:broader|wider) (?:trend|movement|context|shift|history|conversation)s?\b",
            r"\b(?:enduring|lasting) (?:legacy|impact|influence)\b",
            r"\bsetting the stage for\b|\bindelible mark\b|\bdeeply rooted\b|\bevolving landscape\b|\bfocal point\b",
            r"\b(?:represent|mark)(?:s|ed|ing)? a (?:significant |major |pivotal |broader )?(?:shift|milestone|departure)\b",
            r"\b(?:shaped|sparked|generated|prompted|contributed to|raising|raised) (?:\w+ ){0,2}"
            r"(?:conversations?|discussions?|debates?|reflection|questions about)\b",
            r"\bthe distinction (?:matters|is important) because\b",
        ]),
        ("source name-dropping", [
            r"\b(?:has|have|had) (?:also )?been (?:featured|profiled|cited|covered|documented|mentioned) (?:in|by|across)\b",
            r"\b(?:was|were|is|are) (?:featured|profiled) in\b|\bindependent coverage\b|\btrade publications\b",
            r"\b(?:local|regional|national|major|prominent) (?:media )?outlets\b",
            r"\b(?:identif(?:y|ies|ied)|lists?|describes?|records?) (?:him|her|them|it) as\b|\b(?:was|were|is|are) identified (?:by|as)\b",
            r"\b(?:active|strong) (?:digital|online|social media) presence\b",
        ]),
        ("copula avoidance", [
            r"\b(?:serv|stand|function|operat)(?:e|es|ed|ing|s)? as\b",
            r"\bboast(?:s|ed|ing)?\b|\bholds? the distinction of\b",
            r"\b(?:features?|offers?|maintains?|represents?|marks?) (?:a|an|the)\b",
        ]),
        ("negative parallelism", [
            r"\bnot (?:just|only|merely|simply)\b|n['\u2019]t (?:just|only|merely|simply)\b",
            r"\b(?:it|this|that)(?:['\u2019]s| is| was) not\b[^.!?\n]{1,70}?\b(?:it|this|that)(?:['\u2019]s| is| was)\b",
            r"\b(?:is|are|was|were) not\b[^.!?\n]{1,60}?,? but\b",
            r"\brather than\b",
            r"\bno \w+, no \w+\b",
        ]),
        ("AI vocabulary", [
            r"(?:^[ \t>*-]*|(?<=[.!?]\s))Additionally,",
            r"\balign(?:s|ed|ing)? with\b|\bbolster(?:s|ed|ing)?\b|\bcrucial\b|\bdeep dive\b|\bdelv(?:e|es|ed|ing)\b",
            r"\bemphasiz(?:e|es|ed|ing)\b|\benduring\b|\benhanc(?:e|es|ed|ing)\b|\bfoster(?:s|ed|ing)?\b",
            r"\bgarner(?:s|ed|ing)?\b|\bhighlight(?:s|ed|ing)?\b|\binterplay\b|\bintrica(?:te|cies|cy)\b",
            r"\blandscape\b|\bmeticulous(?:ly)?\b|\bpivotal\b|\brobust\b|\bshowcas(?:e|es|ed|ing)\b",
            r"\btapestry\b|\btestament\b|\bunderscor(?:e|es|ed|ing)\b|\bvaluable\b|\bvibrant\b",
            r"\bleverag(?:e|es|ed|ing)\b|\bmultifaceted\b|\bprioritiz(?:e|es|ed|ing)\b|\bquietly\b",
            r"\bdependable\b|\bseamless(?:ly)?\b",
        ]),
        ("superficial analysis tail", [
            r",\s+(?:highlighting|underscoring|emphasizing|reflecting|symbolizing|showcasing|ensuring|"
            r"contributing to|fostering|cultivating|encompassing|enhancing|demonstrating|illustrating|"
            r"reinforcing|solidifying|cementing|creating|making it)\b",
            r"\bvaluable insights?\b|\bresonat(?:e|es|ed|ing) with\b",
        ]),
        ("vague attribution", [
            r"\b(?:experts?|observers?|critics?|scholars?|researchers?|analysts?|commentators?|many|some) "
            r"(?:argue|say|believe|note|suggest|agree|contend|point out|have (?:noted|cited|argued|suggested))\b",
            r"\bindustry reports?\b|\bseveral (?:sources|publications|studies)\b|\bstudies (?:show|suggest|have shown)\b",
            r"\b(?:is|are|was|were) (?:widely|generally|often) (?:regarded|considered|recognized|seen|described)\b",
        ]),
        ("vague connection", [
            r"\bin (?:connection|association) with\b|\b(?:closely |widely |particularly |principally )?associated with\b",
            r"\bconnected (?:to|with)\b",
        ]),
        ("promotional tone", [
            r"\bnestled\b|\bin the heart of\b|\bbreathtaking\b|\bstunning\b|\brich (?:\w+ )?(?:heritage|history|tapestry)\b",
            r"\bdiverse (?:array|range)\b|\brenowned\b|\bgroundbreaking\b|\bcommitment to\b|\bnatural beauty\b",
            r"\bworld-class\b|\bcutting-edge\b|\bgame-chang\w+\b|\bmust-(?:see|visit|read)\b",
        ]),
        ("challenges and future formula", [
            r"\bdespite (?:its|their|these|this)\b[^.\n]{0,80}\b(?:faces?|challenges?)\b",
            r"\bfuture (?:outlook|prospects|directions)\b|\bchallenges and (?:legacy|future|opportunities)\b",
            r"\bcontinues? to (?:evolve|thrive|grow|inspire)\b",
        ]),
        ("hedging disclaimer", [
            r"\bit(?:['\u2019]s| is) (?:important|crucial|worth|essential) (?:to (?:note|remember|consider|recognize|mention|differentiate)|noting)\b",
            r"\bworth noting\b|\bwhile specific (?:details|information)\b|\bbased on (?:the )?available information\b",
            r"\bnot (?:widely|extensively|publicly|fully) (?:available|documented|disclosed)\b",
            r"\bshould be (?:treated|presented|understood|read|distinguished)\b|\bshould not be confused with\b",
            r"\bdoes not (?:by itself |on its own )?establish\b|\bmaintains? a low profile\b",
        ]),
        ("chatbot talk", [
            r"\bI hope this helps\b|\b(?:Of course|Certainly|Absolutely|Great question)!|\bYou(?:['\u2019]re| are) absolutely right\b",
            r"\bWould you like\b|\blet me know\b|\bis there anything else\b|\bfeel free to\b",
            r"\bhere(?:['\u2019]s| is) (?:a|an|the|your)\b|\bmore detailed breakdown\b",
            r"\b(?:hope|trust) this (?:message|email|letter) finds you well\b",
        ]),
        ("summary or signposting", [
            r"(?:^[ \t>*-]*|(?<=[.!?]\s))(?:In summary|In conclusion|Overall|To sum up|In essence|Ultimately|In short),",
            r"^#{1,6}\s*(?:Conclusion|Final thoughts|Key takeaways|Summary)\b",
            r"\bin this (?:section|article|post), we (?:will|'ll)\b",
        ]),
        ("stiff synonym", [
            r"\butiliz(?:e|es|ed|ing)\b|\bauthored\b|\brelocated\b|\bpassed away\b|\bcommenced\b|\bendeavou?r(?:s|ed)?\b",
        ]),
    ],
    "pt": [
        ("importância inflada", [
            r"\bdesempenh\w+ (?:um )?papel (?:crucial|fundamental|essencial|vital|central|decisivo|importante|significativo|chave)\b",
            r"\bpapel (?:crucial|fundamental|decisivo|vital|central|essencial)\b",
            r"\b(?:é|são|foi|como) um testemunho\b|\btestemunho d[aeo]s?\b",
            r"\b(?:momento|marco) (?:crucial|decisivo|importante|fundamental|histórico)\b|\bdivisor de águas\b|\bponto de virada\b",
            r"\b(?:destac|sublinh|ressalt|reforç|evidenci)(?:a|am|ou|ando) (?:a |a sua |sua )(?:importância|relevância)\b",
            r"\b(?:tendências?|movimentos?|contextos?|cenários?|mudanças?|debates?) mais ampl[ao]s?\b",
            r"\blegado duradouro\b|\bmarca indelével\b|\bprofundamente enraizad[ao]s?\b|\bem constante evolução\b",
            r"\bpreparando o terreno\b|\bponto focal\b",
            r"\b(?:represent|marc)(?:a|am|ou|aram|ando) uma (?:mudança|virada|transformação|ruptura)\b",
            r"\b(?:moldou|moldaram|gerou|geraram|suscitou|provocou|alimentou|contribuiu para|levanta|levantou) "
            r"(?:\w+ ){0,2}(?:debates?|discussões|conversas|reflexões|questões sobre)\b",
            r"\ba distinção (?:importa|é importante) porque\b",
        ]),
        ("desfile de fontes", [
            r"\b(?:foi|foram|é|são|tem sido|têm sido) (?:destaque|citad[ao]s?|apresentad[ao]s?|retratad[ao]s?|documentad[ao]s?) "
            r"(?:em|na|no|nas|nos|por|pela|pelo)\b",
            r"\bcobertura independente\b|\bpublicações especializadas\b|\bum dos principais especialistas\b",
            r"\bveículos (?:de comunicação )?(?:locais|regionais|nacionais|especializados|de prestígio)\b",
            r"\b(?:o|a|os|as) identifica(?:m)? como\b|\bfoi identificad[ao] (?:por|como)\b",
            r"\bpresença (?:ativa|forte|marcante) (?:nas redes sociais|digital|online)\b",
        ]),
        ("fuga do verbo de ligação", [
            r"\b(?:serv|atu|funcion|oper)(?:e|em|a|am|iu|ia|ava|ou|indo|ando) como\b",
            r"\b(?:ergue-se|destaca-se|se destaca|configura-se|se configura|consolida-se|se consolida|figura) como\b",
            r"\bconstitu(?:i|em|iu)(?:-se)?\b|\bconta(?:m)? com\b|\bostenta(?:m)?\b|\bdetém a distinção\b",
            r"\bpossu(?:i|em|ía|íam)\b|\b(?:apresenta|oferece|representa|mantém)(?:m)? (?:um|uma)\b",
        ]),
        ("paralelismo negativo", [
            r"\bnão (?:(?:é|são|foi|era) )?(?:apenas|só|somente|meramente|simplesmente)\b",
            r"\bnem\b[^.!?\n]{1,40}, nem\b[^.!?\n]{1,40}, (?:apenas|só|somente)\b",
            r"\bnão (?:é|são|foi|era|se trata de|se tratava de)\b[^.!?\n]{1,80}?[,;] (?:é|são|mas|e sim|foi|era|trata-se)\b",
            r"\bem vez de\b|\bao invés de\b|\blonge de ser\b|\b(?:é|são|foi|era|vai|vão) (?:muito )?mais (?:do )?que (?:um|uma|apenas|só)\b",
            r"\bsem \w+, sem \w+\b",
        ]),
        ("vocabulário de IA (adaptado)", [
            r"(?:^[ \t>*-]*|(?<=[.!?]\s))Além disso,",
            r"\bcrucia(?:l|is)\b|\bfundamenta(?:l|is)\b|\bmergulh(?:ar|o|ando|amos|e|a)\b",
            r"\b(?:destac|ressalt|enfatiz|sublinh|evidenci|salient)(?:a|am|ou|ando|ar)\b",
            r"\bduradour[ao]s?\b|\baprimor(?:ar|a|ando|amento)\b|\bpotencializ\w+\b|\bfoment(?:ar|a|ando)\b",
            r"\bintrincad[ao]s?\b|\bpanorama\b|\bcenário\b|\bmeticulos[ao]s?\b|\bminucios[ao]s?\b|\bmeticulosamente\b",
            r"\brobust[ao]s?\b|\btapeçaria\b|\bvalios[ao]s?\b|\bvibrantes?\b|\balavanc(?:ar|a|ando|agem)\b",
            r"\bmultifacetad[ao]s?\b|\bprioriz(?:ar|a|ando)\b|\bjornada\b|\bimpulsion(?:ar|a|ando)\b|\bsinergia\b",
            r"\bnaveg(?:ar|ando|a) (?:\w+ ){0,2}(?:desafios|complexidades?)\b",
            r"\bangari(?:ar|a|ou|ando)\b|\ban\u00e1lise aprofundada\b|\baprofund\w+-se\b",
        ]),
        ("análise superficial no gerúndio", [
            r",\s+(?:destacando|ressaltando|sublinhando|enfatizando|evidenciando|refletindo|simbolizando|"
            r"garantindo|assegurando|contribuindo para|fomentando|promovendo|reforçando|demonstrando|"
            r"ilustrando|consolidando|abrangendo|aprimorando|mostrando|revelando|tornando)\b",
            r"\b(?:insights|percepções) valios[ao]s\b|\b(?:alinha-se|alinham-se|se alinha|se alinham|ressoa) (?:com|a|ao|à)\b",
        ]),
        ("atribuição vaga", [
            r"\b(?:especialistas|observadores|críticos|estudiosos|pesquisadores|analistas|muitos|alguns) "
            r"(?:afirmam|argumentam|dizem|apontam|defendem|consideram|sugerem|acreditam|destacam|concordam)\b",
            r"\b(?:estudos|pesquisas) (?:mostram|indicam|sugerem|apontam|comprovam|revelam)\b",
            r"\b(?:é|são|foi) amplamente (?:reconhecid|considerad|vist|aceit)[ao]s?\b",
            r"\bvárias (?:fontes|publicações)\b|\bdiversos (?:estudos|especialistas)\b|\brelatórios do setor\b",
        ]),
        ("conexão vaga", [
            r"\bem (?:conexão|associação) com\b|\b(?:associad|ligad|conectad|vinculad)[ao]s? (?:a|à|ao|aos|às|com)\b",
        ]),
        ("tom promocional", [
            r"\baninhad[ao]s?\b|\bno coração d[aeo]\b|\bde tirar o fôlego\b|\bdeslumbrantes?\b",
            r"\bric[ao] (?:patrimônio|herança|história|tapeçaria|cultura)\b|\b(?:gama diversificada|ampla gama)\b",
            r"\brenomad[ao]s?\b|\bcompromisso com\b|\bbeleza natural\b|\bde ponta\b|\bexperiência única\b",
            r"\bsoluções inovadoras\b|\breferência em\b|\bde classe mundial\b",
        ]),
        ("fórmula de desafios e futuro", [
            r"\bapesar d(?:e|os|as|o|a) (?:seus?|suas?|ess[ae]s|sua)\b[^.\n]{0,80}\b(?:enfrenta|desafios?)\b",
            r"\bapesar desses desafios\b|\bperspectivas futuras\b|\bdesafios e (?:legado|perspectivas|oportunidades)\b",
            r"\bcontinua(?:m)? a (?:evoluir|prosperar|crescer|inspirar)\b",
        ]),
        ("ressalva didática", [
            r"\b(?:vale|cabe|convém|importa) (?:ressaltar|destacar|lembrar|notar|mencionar|salientar|observar|frisar)\b",
            r"\bé (?:importante|crucial|fundamental|essencial|válido) (?:notar|ressaltar|destacar|lembrar|observar|mencionar|salientar|considerar)\b",
            r"\bembora (?:os |as )?(?:detalhes|informações) específic[ao]s\b|\bcom base nas informações disponíveis\b",
            r"\bnão (?:é|são|está|estão) amplamente (?:disponíve(?:l|is)|documentad[ao]s?|divulgad[ao]s?)\b",
            r"\bdeve(?:m)? ser (?:tratad|entendid|lid|apresentad)[ao]s? como\b|\bnão deve(?:m)? ser confundid[ao]s? com\b",
            r"\bnão estabelece, por si só\b|\bmantém um perfil discreto\b",
        ]),
        ("fala de chatbot", [
            r"\bespero que (?:isso|isto) ajude\b|\b(?:Claro|Certamente|Com certeza|Perfeito|Ótima pergunta)!",
            r"\bvocê tem (?:toda a |toda |total )?razão\b|\b(?:gostaria|quer) que eu\b",
            r"\bse (?:quiser|preferir|desejar), posso\b|\bme avise\b|\bé só (?:me )?(?:avisar|pedir|falar)\b",
            r"\bespero que esta mensagem (?:o|a|os|as|te|lhe) encontre bem\b",
            r"\bfico à disposição\b|\baqui (?:está|vai) (?:um|uma|o|a|seu|sua)\b|\bmais alguma coisa\b",
        ]),
        ("resumo ou anúncio", [
            r"(?:^[ \t>*-]*|(?<=[.!?]\s))(?:Em resumo|Em suma|Em conclusão|Em síntese|No geral|De modo geral|Em última análise|Concluindo),",
            r"^#{1,6}\s*(?:Conclusão|Considerações finais|Principais aprendizados|Resumo)\b",
            r"\b(?:nesta seção|neste artigo|neste texto),? (?:vamos|iremos|exploraremos|abordaremos)\b",
        ]),
        ("sinônimo empolado ou decalque", [
            r"\butiliz(?:ar|a|am|ou|ando|ado|ada)\b|\bveio a falecer\b|\brealiz(?:ar|a|ou) a (?:compra|venda|entrega|análise)\b",
            r"\bendereçar (?:o|a|os|as|um|uma) (?:problema|questão|desafio)s?\b|\bao final do dia\b|\bmergulho profundo\b",
            r"\bdesbloque(?:ar|ia|ando) (?:o |todo o )?potencial\b",
        ]),
    ],
}

# ------------------------------------------------------------- structure

SMALL = set(
    "a an and as at but by for from in into nor of on or per the to vs via with "
    "o os um uma uns umas e ou mas de do da dos das em no na nos nas por para com sem "
    "sob sobre entre ao aos que se".split()
) | {"à", "às", "até"}

HEADING = re.compile(r"^(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$", re.M)
BOLD = re.compile(r"\*\*[^*\n]+\*\*|__[^_\n]+__")
INLINE_HEADER = re.compile(
    r"^[ \t]*(?:[-*+\u2022]|\d+[.)])[ \t]+(?:\*\*|__)[^*_\n]{1,80}?(?::(?:\*\*|__)|(?:\*\*|__)[ \t]*[:\u2013\u2014-])",
    re.M,
)
WORD = re.compile(r"[^\W\d_]+(?:['\u2019-][^\W\d_]+)*")
TRIAD = re.compile(
    r"\b[\w'\u2019-]+(?: [\w'\u2019-]+){0,3}, [\w'\u2019-]+(?: [\w'\u2019-]+){0,3},? (?:and|or|e|ou) [\w'\u2019-]+"
)

PT_STOP = set("de que não uma para com os as em é do da um se por mais mas como ao das dos também isso são".split())
EN_STOP = set("the and of to in is that it for with as was on are this be by not but from have an or".split())


def looks_title_case(heading):
    words = WORD.findall(re.sub(r"[*_`\[\]]", "", heading))
    rest = [w for w in words[1:] if w.lower() not in SMALL and not (len(w) > 1 and w.isupper())]
    if not rest:
        return False
    capped = sum(1 for w in rest if w[0].isupper())
    return capped == len(rest)


def detect_lang(words):
    lower = [w.lower() for w in words]
    pt = sum(1 for w in lower if w in PT_STOP)
    en = sum(1 for w in lower if w in EN_STOP)
    if min(pt, en) > 0.25 * max(pt, en, 1):
        return "both"  # mixed text, for example a draft that is half translated
    return "pt" if pt > en else "en"


# ----------------------------------------------------------------- output

def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def snippet(raw, start, end, pad=32):
    ls = raw.rfind("\n", 0, start) + 1
    le = raw.find("\n", end)
    le = len(raw) if le == -1 else le
    a, b = max(ls, start - pad), min(le, end + pad)
    return ("..." if a > ls else "") + raw[a:b].strip() + ("..." if b < le else "")


def collect(pattern, scan_text, raw):
    return [(line_of(raw, m.start()), snippet(raw, m.start(), m.end())) for m in pattern.finditer(scan_text)]


def show(title, hits, limit, hint=None):
    head = f"  {title}: {len(hits)}"
    if hint and hits:
        head += f"  ({hint})"
    print(head)
    for line, text in hits[:limit]:
        print(f"    L{line}: {text}")
    if len(hits) > limit:
        rest = sorted({line for line, _ in hits[limit:]})
        print(f"    ... {len(hits) - limit} more on lines " + ", ".join(map(str, rest)))


def main():
    ap = argparse.ArgumentParser(description="Mechanical scan for the text-review skill.")
    ap.add_argument("file", help="path to a text or Markdown file, or - for stdin")
    ap.add_argument("--lang", choices=["en", "pt", "both", "auto"], default="auto")
    ap.add_argument("--all", action="store_true", help="print every hit instead of the first 8 per check")
    args = ap.parse_args()

    if args.file == "-":
        raw = sys.stdin.read()
    else:
        with open(args.file, encoding="utf-8") as fh:
            raw = fh.read()
    limit = 10**6 if args.all else 8

    no_code = blank(blank(raw, FENCE), INLINE_CODE)
    prose = blank(no_code, URL)
    fm = FRONTMATTER.match(raw)
    body = prose[fm.end():] if fm else prose
    body_offset = fm.end() if fm else 0

    words = WORD.findall(body)
    lang = detect_lang(words) if args.lang == "auto" else args.lang
    langs = ["en", "pt"] if lang == "both" else [lang]
    name = "stdin" if args.file == "-" else args.file
    print(f"text-review scan: {name}  (lang: {lang}, {len(words)} words)\n")

    print("HOUSE STYLE (exact: fix every hit)")
    for title, pattern, hint in HOUSE:
        show(title, collect(pattern, prose, raw), limit, hint)

    print("\nSTRUCTURE")
    title_case, skipped, h1 = [], [], []
    prev = 0
    for m in HEADING.finditer(body):
        level, text = len(m.group(1)), m.group(2)
        line = line_of(raw, body_offset + m.start())
        if looks_title_case(text):
            title_case.append((line, text))
        if prev and level > prev + 1:
            skipped.append((line, f"h{prev} -> h{level}: {text}"))
        if level == 1:
            h1.append((line, text))
        prev = level
    if fm:
        t = re.search(r"^title:[ \t]*['\"]?(.+?)['\"]?[ \t]*$", fm.group(0), re.M)
        if t and looks_title_case(t.group(1)):
            title_case.append((line_of(raw, t.start()), "frontmatter title: " + t.group(1)))
    show("headings that look like Title Case", title_case, limit, "use sentence case; ignore proper nouns")
    show("skipped heading levels", skipped, limit)
    if len(h1) > 1:
        show("multiple level 1 headings", h1, limit)
    bold = collect(BOLD, body, raw[body_offset:])
    per_k = 1000 * len(bold) / max(len(words), 1)
    print(f"  bold spans: {len(bold)}  ({per_k:.1f} per 1000 words)")
    inline = [(l + raw.count("\n", 0, body_offset), s) for l, s in collect(INLINE_HEADER, body, raw[body_offset:])]
    show("inline-header list items", inline, limit, "bold label plus colon: rewrite as prose or a plain list")

    print("\nRESIDUE (chatbot artifacts and unfilled placeholders)")
    residue = []
    for rx in RESIDUE:
        residue += collect(re.compile(rx, FLAGS), no_code, raw)
    show("artifacts", sorted(residue), limit)

    print("\nCANDIDATE PATTERNS (heuristic: judge each in context, density matters)")
    for code in langs:
        if len(langs) > 1:
            print(f"  [{code}]")
        for title, regexes in PATTERNS[code]:
            hits = []
            for rx in regexes:
                hits += collect(re.compile(rx, FLAGS), prose, raw)
            hits = sorted(set(hits))
            if hits:
                show(title, hits, limit)

    print("\nRHYTHM (reference only: sentence length is not a sign)")
    flat = re.sub(r"^[ \t]*(?:#{1,6}|[-*+>]|\d+[.)])[ \t]+", "", body, flags=re.M)
    lengths = [n for n in (len(WORD.findall(s)) for s in re.split(r"(?<=[.!?])\s+|\n{2,}", flat)) if n >= 3]
    if len(lengths) >= 5:
        mid = sum(1 for n in lengths if 8 <= n <= 21)
        print(
            f"  sentences: {len(lengths)}, median {statistics.median(lengths):.0f} words, "
            f"stdev {statistics.pstdev(lengths):.1f}, {100 * mid // len(lengths)}% between 8 and 21 words"
        )
    by_line = defaultdict(int)
    for m in TRIAD.finditer(body):
        by_line[line_of(raw, body_offset + m.start())] += 1
    total = sum(by_line.values())
    where = ", ".join(f"L{n}" for n in sorted(by_line)[:40])
    print(f"  lists of three (A, B and C): {total}" + (f"  on {where}" if total else ""))


if __name__ == "__main__":
    main()
