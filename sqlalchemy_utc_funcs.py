"""مولّد تلقائياً — مكتبة sqlalchemy_utc لـ APL.

مكتبة sqlalchemy_utc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_utc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_UTC_FUNCS = {
    "سقلالتشيمي_وتك_تيميزون_وتك": "sqlalchemy_utc.timezone.Utc",
    "سقلالتشيمي_وتك_تيميزون_وتك_تزنام": "sqlalchemy_utc.timezone.Utc.tzname",
    "سقلالتشيمي_وتك_تيميزون_وتك_دست": "sqlalchemy_utc.timezone.Utc.dst",
    "سقلالتشيمي_وتك_تيميزون_وتك_وتكوفسيت": "sqlalchemy_utc.timezone.Utc.utcoffset",
    "سقلالتشيمي_وتك_سقلتيبيس_وتك_تاريخ_وقت": "sqlalchemy_utc.sqltypes.UtcDateTime",
    "سقلالتشيمي_وتك_سقلتيبيس_وتك_تاريخ_وقت_بروسيس_بيند_بارام": "sqlalchemy_utc.sqltypes.UtcDateTime.process_bind_param",
    "سقلالتشيمي_وتك_سقلتيبيس_وتك_تاريخ_وقت_بروسيس_نتيجة_قيمة": "sqlalchemy_utc.sqltypes.UtcDateTime.process_result_value",
    "سقلالتشيمي_وتك_نو_افتراضي_سقل_وتكنو": "sqlalchemy_utc.now.default_sql_utcnow",
    "سقلالتشيمي_وتك_نو_سقليت_سقل_وتكنو": "sqlalchemy_utc.now.sqlite_sql_utcnow",
    "سقلالتشيمي_وتك_نو_مسقل_سقل_وتكنو": "sqlalchemy_utc.now.mssql_sql_utcnow",
    "سقلالتشيمي_وتك_نو_ميسقل_سقل_وتكنو": "sqlalchemy_utc.now.mysql_sql_utcnow",
    "سقلالتشيمي_وتك_نو_وتكنو": "sqlalchemy_utc.now.utcnow",
}

SQLALCHEMY_UTC_CONSTS = {
}

IMPORT_MODULES = ['sqlalchemy_utc', 'sqlalchemy_utc.now', 'sqlalchemy_utc.sqltypes', 'sqlalchemy_utc.timezone']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_utc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_UTC_HELP = [
    "# sqlalchemy_utc - مكتبة sqlalchemy_utc للغة APL",
]

_SQLALCHEMY_UTC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_utc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_UTC_CONSTS:
        return SQLALCHEMY_UTC_CONSTS[word]
    if word in SQLALCHEMY_UTC_FUNCS:
        return SQLALCHEMY_UTC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_UTC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_UTC_TOKEN.sub(_sqlalchemy_utc_replace, text)
