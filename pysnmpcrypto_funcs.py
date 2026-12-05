"""مولّد تلقائياً — مكتبة pysnmpcrypto لـ APL.

مكتبة pysnmpcrypto للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysnmpcrypto، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSNMPCRYPTO_FUNCS = {
    "بيسنمبكريبتو_ايس_ديكريبت": "pysnmpcrypto.aes.decrypt",
    "بيسنمبكريبتو_ايس_ينكريبت": "pysnmpcrypto.aes.encrypt",
    "بيسنمبكريبتو_بيسنمب_كريبتو_خطأ": "pysnmpcrypto.PysnmpCryptoError",
    "بيسنمبكريبتو_جينيريك_ديكريبت": "pysnmpcrypto.generic_decrypt",
    "بيسنمبكريبتو_جينيريك_ينكريبت": "pysnmpcrypto.generic_encrypt",
    "بيسنمبكريبتو_ديس_3_ديكريبت": "pysnmpcrypto.des3.decrypt",
    "بيسنمبكريبتو_ديس_3_ينكريبت": "pysnmpcrypto.des3.encrypt",
    "بيسنمبكريبتو_ديس_ديكريبت": "pysnmpcrypto.des.decrypt",
    "بيسنمبكريبتو_ديس_ينكريبت": "pysnmpcrypto.des.encrypt",
}

PYSNMPCRYPTO_CONSTS = {
    "بيسنمبكريبتو_ايس_كريبتوجرافي": "pysnmpcrypto.aes.CRYPTOGRAPHY",
    "بيسنمبكريبتو_ديس_3_كريبتوجرافي": "pysnmpcrypto.des3.CRYPTOGRAPHY",
    "بيسنمبكريبتو_ديس_كريبتوجرافي": "pysnmpcrypto.des.CRYPTOGRAPHY",
    "بيسنمبكريبتو_كريبتوجرافي": "pysnmpcrypto.CRYPTOGRAPHY",
}

IMPORT_MODULES = ['pysnmpcrypto', 'pysnmpcrypto.aes', 'pysnmpcrypto.des', 'pysnmpcrypto.des3']
IMPORT_CHECK = r"(?<![\w.])(?:pysnmpcrypto)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSNMPCRYPTO_HELP = [
    "# pysnmpcrypto - مكتبة pysnmpcrypto للغة APL",
]

_PYSNMPCRYPTO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysnmpcrypto_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSNMPCRYPTO_CONSTS:
        return PYSNMPCRYPTO_CONSTS[word]
    if word in PYSNMPCRYPTO_FUNCS:
        return PYSNMPCRYPTO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSNMPCRYPTO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSNMPCRYPTO_TOKEN.sub(_pysnmpcrypto_replace, text)
