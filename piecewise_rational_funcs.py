"""مولّد تلقائياً — مكتبة piecewise_rational لـ APL.

مكتبة piecewise_rational للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية piecewise_rational، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIECEWISE_RATIONAL_FUNCS = {
    "بيسيويس_راتيونال_راتيونالكوبيك_راتيونال_كوبيك_كونترول_باراميتير_إلى_فيت_ثانية_ديريفاتيف_عند_يسار_سيد": "piecewise_rational.rationalcubic.rational_cubic_control_parameter_to_fit_second_derivative_at_left_side",
    "بيسيويس_راتيونال_راتيونالكوبيك_راتيونال_كوبيك_كونترول_باراميتير_إلى_فيت_ثانية_ديريفاتيف_عند_يمين_سيد": "piecewise_rational.rationalcubic.rational_cubic_control_parameter_to_fit_second_derivative_at_right_side",
    "بيسيويس_راتيونال_راتيونالكوبيك_راتيونال_كوبيك_ينتيربولاتيون": "piecewise_rational.rationalcubic.rational_cubic_interpolation",
    "بيسيويس_راتيونال_راتيونالكوبيك_كونفيكس_راتيونال_كوبيك_كونترول_باراميتير_إلى_فيت_ثانية_ديريفاتيف_عند_يسار_سيد": "piecewise_rational.rationalcubic.convex_rational_cubic_control_parameter_to_fit_second_derivative_at_left_side",
    "بيسيويس_راتيونال_راتيونالكوبيك_كونفيكس_راتيونال_كوبيك_كونترول_باراميتير_إلى_فيت_ثانية_ديريفاتيف_عند_يمين_سيد": "piecewise_rational.rationalcubic.convex_rational_cubic_control_parameter_to_fit_second_derivative_at_right_side",
    "بيسيويس_راتيونال_راتيونالكوبيك_مينيموم_راتيونال_كوبيك_كونترول_باراميتير": "piecewise_rational.rationalcubic.minimum_rational_cubic_control_parameter",
}

PIECEWISE_RATIONAL_CONSTS = {
    "بيسيويس_راتيونال_راتيونالكوبيك_DBL_MAX": "piecewise_rational.rationalcubic.DBL_MAX",
    "بيسيويس_راتيونال_راتيونالكوبيك_DBL_MIN": "piecewise_rational.rationalcubic.DBL_MIN",
    "بيسيويس_راتيونال_راتيونالكوبيك_DBL_يبسيلون": "piecewise_rational.rationalcubic.DBL_EPSILON",
    "بيسيويس_راتيونال_كونستانتس_DBL_MAX": "piecewise_rational.constants.DBL_MAX",
    "بيسيويس_راتيونال_كونستانتس_DBL_MIN": "piecewise_rational.constants.DBL_MIN",
    "بيسيويس_راتيونال_كونستانتس_DBL_يبسيلون": "piecewise_rational.constants.DBL_EPSILON",
}

IMPORT_MODULES = ['piecewise_rational', 'piecewise_rational.constants', 'piecewise_rational.rationalcubic']
IMPORT_CHECK = r"(?<![\w.])(?:piecewise_rational)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIECEWISE_RATIONAL_HELP = [
    "# piecewise_rational - مكتبة piecewise_rational للغة APL",
]

_PIECEWISE_RATIONAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _piecewise_rational_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIECEWISE_RATIONAL_CONSTS:
        return PIECEWISE_RATIONAL_CONSTS[word]
    if word in PIECEWISE_RATIONAL_FUNCS:
        return PIECEWISE_RATIONAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIECEWISE_RATIONAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIECEWISE_RATIONAL_TOKEN.sub(_piecewise_rational_replace, text)
