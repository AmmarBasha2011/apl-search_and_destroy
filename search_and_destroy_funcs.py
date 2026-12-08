"""مولّد تلقائياً — مكتبة search_and_destroy لـ APL.

مكتبة classes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية classes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SEARCH_AND_DESTROY_FUNCS = {
    "كلاسيس_انيماتيون_انيماتيون": "classes.animation.Animation",
    "كلاسيس_انيماتيون_انيماتيون_التالي": "classes.animation.Animation.next",
    "كلاسيس_انيماتيون_انيماتيون_بريف": "classes.animation.Animation.prev",
    "كلاسيس_انيماتيون_انيماتيون_بلي": "classes.animation.Animation.play",
    "كلاسيس_انيماتيون_انيماتيون_ريسيت": "classes.animation.Animation.reset",
    "كلاسيس_انيماتيون_انيماتيون_سيليكت": "classes.animation.Animation.select",
    "كلاسيس_انيماتيون_انيماتيون_كورينت": "classes.animation.Animation.current",
}

SEARCH_AND_DESTROY_CONSTS = {
}

IMPORT_MODULES = ['classes', 'classes.animation']
IMPORT_CHECK = r"(?<![\w.])(?:classes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SEARCH_AND_DESTROY_HELP = [
    "# search_and_destroy - مكتبة classes للغة APL",
]

_SEARCH_AND_DESTROY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _search_and_destroy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SEARCH_AND_DESTROY_CONSTS:
        return SEARCH_AND_DESTROY_CONSTS[word]
    if word in SEARCH_AND_DESTROY_FUNCS:
        return SEARCH_AND_DESTROY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SEARCH_AND_DESTROY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SEARCH_AND_DESTROY_TOKEN.sub(_search_and_destroy_replace, text)
