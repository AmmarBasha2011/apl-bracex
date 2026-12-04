"""مولّد تلقائياً — مكتبة bracex لـ APL.

مكتبة bracex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bracex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BRACEX_FUNCS = {
    "براسيكس_سينتينيل": "bracex.Sentinel",
    "براسيكس_صحيح_64": "bracex.int64",
    "براسيكس_نص_تكرار": "bracex.StringIter",
    "براسيكس_نص_تكرار_ادفانك": "bracex.StringIter.advance",
    "براسيكس_نص_تكرار_بريفياوس": "bracex.StringIter.previous",
    "براسيكس_نص_تكرار_ريويند": "bracex.StringIter.rewind",
    "براسيكس_نص_تكرار_طابق": "bracex.StringIter.match",
    "براسيكس_نص_تكرار_يتيرنيكست": "bracex.StringIter.iternext",
    "براسيكس_يكسباند": "bracex.expand",
    "براسيكس_يكسباند_2": "bracex.iexpand",
    "براسيكس_يكسباند_براك": "bracex.ExpandBrace",
    "براسيكس_يكسباند_براك_اكاونت": "bracex.ExpandBrace.account",
    "براسيكس_يكسباند_براك_جلب_تسلسل": "bracex.ExpandBrace.get_sequence",
    "براسيكس_يكسباند_براك_جلب_حرف_مدى": "bracex.ExpandBrace.get_char_range",
    "براسيكس_يكسباند_براك_جلب_صحيح_مدى": "bracex.ExpandBrace.get_int_range",
    "براسيكس_يكسباند_براك_جلب_ليتيرالس": "bracex.ExpandBrace.get_literals",
    "براسيكس_يكسباند_براك_جلب_مدى": "bracex.ExpandBrace.get_range",
    "براسيكس_يكسباند_براك_جلب_يسكاب": "bracex.ExpandBrace.get_escape",
    "براسيكس_يكسباند_براك_ريليس_يكسباندينج": "bracex.ExpandBrace.release_expanding",
    "براسيكس_يكسباند_براك_سطّح": "bracex.ExpandBrace.flatten",
    "براسيكس_يكسباند_براك_سكان_جمّع": "bracex.ExpandBrace.scan_group",
    "براسيكس_يكسباند_براك_سكواش": "bracex.ExpandBrace.squash",
    "براسيكس_يكسباند_براك_سلسلة": "bracex.ExpandBrace.chain",
    "براسيكس_يكسباند_براك_ضبط_يكسباندينج": "bracex.ExpandBrace.set_expanding",
    "براسيكس_يكسباند_براك_فورمات_قيم": "bracex.ExpandBrace.format_values",
    "براسيكس_يكسباند_براك_لوكس_ليك_تسلسل": "bracex.ExpandBrace.looks_like_sequence",
    "براسيكس_يكسباند_براك_ليتيرال_نص": "bracex.ExpandBrace.literal_text",
    "براسيكس_يكسباند_براك_هل_يكسباندينج": "bracex.ExpandBrace.is_expanding",
    "براسيكس_يكسباند_براك_يكسباند": "bracex.ExpandBrace.expand",
    "براسيكس_يكسباند_براك_يكسباند_نص": "bracex.ExpandBrace.expand_str",
    "براسيكس_يكسباند_براك_يكسباند_يسولاتيد": "bracex.ExpandBrace.expand_isolated",
    "براسيكس_يكسبانسيون_حد_استثناء": "bracex.ExpansionLimitException",
}

BRACEX_CONSTS = {
    "براسيكس_EMPTY": "bracex.EMPTY",
    "براسيكس_MAX_INT_64": "bracex.MAX_INT_64",
    "براسيكس_MAX_NEG_INT_64": "bracex.MAX_NEG_INT_64",
    "براسيكس_افتراضي_LIMIT": "bracex.DEFAULT_LIMIT",
}

IMPORT_MODULES = ['bracex']
IMPORT_CHECK = r"(?<![\w.])(?:bracex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BRACEX_HELP = [
    "# bracex - مكتبة bracex للغة APL",
]

_BRACEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bracex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BRACEX_CONSTS:
        return BRACEX_CONSTS[word]
    if word in BRACEX_FUNCS:
        return BRACEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BRACEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BRACEX_TOKEN.sub(_bracex_replace, text)
