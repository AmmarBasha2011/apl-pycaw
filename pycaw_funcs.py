"""مولّد تلقائياً — مكتبة pycaw لـ APL.

مكتبة pycaw للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycaw، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCAW_FUNCS = {
}

PYCAW_CONSTS = {
}

IMPORT_MODULES = ['pycaw']
IMPORT_CHECK = r"(?<![\w.])(?:pycaw)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCAW_HELP = [
    "# pycaw - مكتبة pycaw للغة APL",
]

_PYCAW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycaw_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCAW_CONSTS:
        return PYCAW_CONSTS[word]
    if word in PYCAW_FUNCS:
        return PYCAW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCAW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCAW_TOKEN.sub(_pycaw_replace, text)
