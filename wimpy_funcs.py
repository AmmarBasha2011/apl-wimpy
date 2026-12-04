"""مولّد تلقائياً — مكتبة wimpy لـ APL.

مكتبة wimpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wimpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WIMPY_FUNCS = {
    "ويمبي_وتيل_تشونكس": "wimpy.util.chunks",
    "ويمبي_وتيل_جراوبير": "wimpy.util.grouper",
    "ويمبي_وتيل_ستريب_بريفيكس": "wimpy.util.strip_prefix",
    "ويمبي_وتيل_ستريب_سوفيكس": "wimpy.util.strip_suffix",
    "ويمبي_وتيل_سيلينج_ديفيسيون": "wimpy.util.ceiling_division",
    "ويمبي_وتيل_مخزّن_بروبيرتي": "wimpy.util.cached_property",
    "ويمبي_وتيل_هل_سوبسيكوينك": "wimpy.util.is_subsequence",
    "ويمبي_وتيل_وركينج_ديريكتوري": "wimpy.util.working_directory",
    "ويمبي_يكسيبتيونس_ويمبي_خطأ": "wimpy.exceptions.WimpyError",
}

WIMPY_CONSTS = {
}

IMPORT_MODULES = ['wimpy', 'wimpy.exceptions', 'wimpy.util']
IMPORT_CHECK = r"(?<![\w.])(?:wimpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WIMPY_HELP = [
    "# wimpy - مكتبة wimpy للغة APL",
]

_WIMPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wimpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WIMPY_CONSTS:
        return WIMPY_CONSTS[word]
    if word in WIMPY_FUNCS:
        return WIMPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WIMPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WIMPY_TOKEN.sub(_wimpy_replace, text)
