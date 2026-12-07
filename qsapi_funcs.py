"""مولّد تلقائياً — مكتبة qsapi لـ APL.

مكتبة qsAPI للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qsAPI، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QSAPI_FUNCS = {
    "قس_API_قس_API_QPS": "qsAPI.qsAPI.QPS",
    "قس_API_قس_API_QPS_احذف_سيسيون": "qsAPI.qsAPI.QPS.DeleteSession",
    "قس_API_قس_API_QPS_احذف_وسير": "qsAPI.qsAPI.QPS.DeleteUser",
    "قس_API_قس_API_QPS_جلب_سيسيون": "qsAPI.qsAPI.QPS.GetSession",
    "قس_API_قس_API_QPS_جلب_وسير": "qsAPI.qsAPI.QPS.GetUser",
    "قس_API_قس_API_QRS": "qsAPI.qsAPI.QRS",
    "قس_API_قس_API_QRS_اب_احذف": "qsAPI.qsAPI.QRS.AppDelete",
    "قس_API_قس_API_QRS_اب_انسخ": "qsAPI.qsAPI.QRS.AppCopy",
    "قس_API_قس_API_QRS_اب_بوبليش": "qsAPI.qsAPI.QRS.AppPublish",
    "قس_API_قس_API_QRS_اب_جلب": "qsAPI.qsAPI.QRS.AppGet",
    "قس_API_قس_API_QRS_اب_حدّث": "qsAPI.qsAPI.QRS.AppUpdate",
    "قس_API_قس_API_QRS_اب_ريبلاك": "qsAPI.qsAPI.QRS.AppReplace",
    "قس_API_قس_API_QRS_اب_ريلود": "qsAPI.qsAPI.QRS.AppReload",
    "قس_API_قس_API_QRS_اب_قاموس_اتريبوتيس": "qsAPI.qsAPI.QRS.AppDictAttributes",
    "قس_API_قس_API_QRS_اب_ميجرات": "qsAPI.qsAPI.QRS.AppMigrate",
    "قس_API_قس_API_QRS_اب_وبجيكت_ابروف": "qsAPI.qsAPI.QRS.AppObjectApprove",
    "قس_API_قس_API_QRS_اب_وبجيكت_احذف": "qsAPI.qsAPI.QRS.AppObjectDelete",
    "قس_API_قس_API_QRS_اب_وبجيكت_بوبليش": "qsAPI.qsAPI.QRS.AppObjectPublish",
    "قس_API_قس_API_QRS_اب_وبجيكت_جلب": "qsAPI.qsAPI.QRS.AppObjectGet",
    "قس_API_قس_API_QRS_اب_وبجيكت_حدّث": "qsAPI.qsAPI.QRS.AppObjectUpdate",
    "قس_API_قس_API_QRS_اب_وبجيكت_عدد": "qsAPI.qsAPI.QRS.AppObjectCount",
    "قس_API_قس_API_QRS_اب_وبلود": "qsAPI.qsAPI.QRS.AppUpload",
    "قس_API_قس_API_QRS_اب_يكسبورت": "qsAPI.qsAPI.QRS.AppExport",
    "قس_API_قس_API_QRS_بروبيرتيس_جلب": "qsAPI.qsAPI.QRS.PropertiesGet",
    "قس_API_قس_API_QRS_تاجس_قاموس_اتريبوتيس": "qsAPI.qsAPI.QRS.TagsDictAttributes",
    "قس_API_قس_API_QRS_تدفق_إنشاء": "qsAPI.qsAPI.QRS.StreamCreate",
    "قس_API_قس_API_QRS_تدفق_احذف": "qsAPI.qsAPI.QRS.StreamDelete",
    "قس_API_قس_API_QRS_تدفق_جلب": "qsAPI.qsAPI.QRS.StreamGet",
    "قس_API_قس_API_QRS_تدفق_حدّث": "qsAPI.qsAPI.QRS.StreamUpdate",
    "قس_API_قس_API_QRS_تدفق_قاموس_اتريبوتيس": "qsAPI.qsAPI.QRS.StreamDictAttributes",
    "قس_API_قس_API_QRS_جلب_اباوت": "qsAPI.qsAPI.QRS.getAbout",
    "قس_API_قس_API_QRS_جلب_ديسكريبتيون": "qsAPI.qsAPI.QRS.getDescription",
    "قس_API_قس_API_QRS_جلب_سيرفير_فيرسيون": "qsAPI.qsAPI.QRS.getServerVersion",
    "قس_API_قس_API_QRS_جلب_ينوم": "qsAPI.qsAPI.QRS.getEnum",
    "قس_API_قس_API_QRS_ريلود_تاسك_جلب": "qsAPI.qsAPI.QRS.ReloadTaskGet",
    "قس_API_قس_API_QRS_سيستيم_روليس_إنشاء": "qsAPI.qsAPI.QRS.SystemRulesCreate",
    "قس_API_قس_API_QRS_سيستيم_روليس_جلب": "qsAPI.qsAPI.QRS.SystemRulesGet",
    "قس_API_قس_API_QRS_سيستيم_روليس_قاموس_اتريبوتيس": "qsAPI.qsAPI.QRS.SystemRulesDictAttributes",
    "قس_API_قس_API_QRS_عدد": "qsAPI.qsAPI.QRS.count",
    "قس_API_قس_API_QRS_ليسينس_اكسيس_احذف": "qsAPI.qsAPI.QRS.LicenseAccessDelete",
    "قس_API_قس_API_QRS_ليسينس_اكسيس_جلب": "qsAPI.qsAPI.QRS.LicenseAccessGet",
    "قس_API_قس_API_QRS_ليسينس_اكسيس_عدد": "qsAPI.qsAPI.QRS.LicenseAccessCount",
    "قس_API_قس_API_QRS_ليسينس_وساج_سوماري": "qsAPI.qsAPI.QRS.LicenseUsageSummary",
    "قس_API_قس_API_QRS_وسير_احذف": "qsAPI.qsAPI.QRS.UserDelete",
    "قس_API_قس_API_QRS_وسير_جلب": "qsAPI.qsAPI.QRS.UserGet",
    "قس_API_قس_API_QRS_وسير_حدّث": "qsAPI.qsAPI.QRS.UserUpdate",
    "قس_API_قس_API_QRS_وسير_قاموس_اتريبوتيس": "qsAPI.qsAPI.QRS.UserDictAttributes",
}

QSAPI_CONSTS = {
}

IMPORT_MODULES = ['qsAPI', 'qsAPI.qsAPI']
IMPORT_CHECK = r"(?<![\w.])(?:qsAPI)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QSAPI_HELP = [
    "# qsapi - مكتبة qsAPI للغة APL",
]

_QSAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qsapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QSAPI_CONSTS:
        return QSAPI_CONSTS[word]
    if word in QSAPI_FUNCS:
        return QSAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QSAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QSAPI_TOKEN.sub(_qsapi_replace, text)
