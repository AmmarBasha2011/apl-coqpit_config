"""مولّد تلقائياً — مكتبة coqpit_config لـ APL.

مكتبة coqpit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية coqpit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COQPIT_CONFIG_FUNCS = {
    "كوقبيت_كوقبيت_تشيك_ارجومينت": "coqpit.coqpit.check_argument",
    "كوقبيت_كوقبيت_سيرياليزابل": "coqpit.coqpit.Serializable",
    "كوقبيت_كوقبيت_سيرياليزابل_إلى_قاموس": "coqpit.coqpit.Serializable.to_dict",
    "كوقبيت_كوقبيت_سيرياليزابل_ديسيرياليز": "coqpit.coqpit.Serializable.deserialize",
    "كوقبيت_كوقبيت_سيرياليزابل_ديسيرياليز_يموتابل": "coqpit.coqpit.Serializable.deserialize_immutable",
    "كوقبيت_كوقبيت_سيرياليزابل_سيرياليز": "coqpit.coqpit.Serializable.serialize",
    "كوقبيت_كوقبيت_سيرياليزابل_فاليدات": "coqpit.coqpit.Serializable.validate",
    "كوقبيت_كوقبيت_كوقبيت": "coqpit.coqpit.Coqpit",
    "كوقبيت_كوقبيت_كوقبيت_إلى_جسون": "coqpit.coqpit.Coqpit.to_json",
    "كوقبيت_كوقبيت_كوقبيت_إلى_قاموس": "coqpit.coqpit.Coqpit.to_dict",
    "كوقبيت_كوقبيت_كوقبيت_انسخ": "coqpit.coqpit.Coqpit.copy",
    "كوقبيت_كوقبيت_كوقبيت_بارس_ارجس": "coqpit.coqpit.Coqpit.parse_args",
    "كوقبيت_كوقبيت_كوقبيت_بارس_كنون_ارجس": "coqpit.coqpit.Coqpit.parse_known_args",
    "كوقبيت_كوقبيت_كوقبيت_برينت": "coqpit.coqpit.Coqpit.pprint",
    "كوقبيت_كوقبيت_كوقبيت_تشيك_قيم": "coqpit.coqpit.Coqpit.check_values",
    "كوقبيت_كوقبيت_كوقبيت_جديد_فروم_قاموس": "coqpit.coqpit.Coqpit.new_from_dict",
    "كوقبيت_كوقبيت_كوقبيت_جلب": "coqpit.coqpit.Coqpit.get",
    "كوقبيت_كوقبيت_كوقبيت_حدّث": "coqpit.coqpit.Coqpit.update",
    "كوقبيت_كوقبيت_كوقبيت_حمّل_جسون": "coqpit.coqpit.Coqpit.load_json",
    "كوقبيت_كوقبيت_كوقبيت_ساف_جسون": "coqpit.coqpit.Coqpit.save_json",
    "كوقبيت_كوقبيت_كوقبيت_عناصر": "coqpit.coqpit.Coqpit.items",
    "كوقبيت_كوقبيت_كوقبيت_فروم_قاموس": "coqpit.coqpit.Coqpit.from_dict",
    "كوقبيت_كوقبيت_كوقبيت_يملك": "coqpit.coqpit.Coqpit.has",
    "كوقبيت_كوقبيت_كوقبيت_ينيت_ارجبارس": "coqpit.coqpit.Coqpit.init_argparse",
    "كوقبيت_كوقبيت_كوقبيت_ينيت_فروم_ارجبارس": "coqpit.coqpit.Coqpit.init_from_argparse",
}

COQPIT_CONFIG_CONSTS = {
    "كوقبيت_كوقبيت_TYPE_تشيكينج": "coqpit.coqpit.TYPE_CHECKING",
    "كوقبيت_كوقبيت_ميسينج": "coqpit.coqpit.MISSING",
    "كوقبيت_ميسينج": "coqpit.MISSING",
}

IMPORT_MODULES = ['coqpit', 'coqpit.coqpit']
IMPORT_CHECK = r"(?<![\w.])(?:coqpit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COQPIT_CONFIG_HELP = [
    "# coqpit_config - مكتبة coqpit للغة APL",
]

_COQPIT_CONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _coqpit_config_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COQPIT_CONFIG_CONSTS:
        return COQPIT_CONFIG_CONSTS[word]
    if word in COQPIT_CONFIG_FUNCS:
        return COQPIT_CONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COQPIT_CONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COQPIT_CONFIG_TOKEN.sub(_coqpit_config_replace, text)
