"""مولّد تلقائياً — مكتبة theine لـ APL.

مكتبة theine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية theine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

THEINE_FUNCS = {
    "ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة": "theine.adapters.django.Cache",
    "ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_أضف": "theine.adapters.django.Cache.add",
    "ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_احذف": "theine.adapters.django.Cache.delete",
    "ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_امسح": "theine.adapters.django.Cache.clear",
    "ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_تاوتش": "theine.adapters.django.Cache.touch",
    "ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_جلب": "theine.adapters.django.Cache.get",
    "ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_ضبط": "theine.adapters.django.Cache.set",
    "ثين_اكتب_بوفير_اكتب_بوفير": "theine.write_buffer.WriteBuffer",
    "ثين_اكتب_بوفير_اكتب_بوفير_أضف": "theine.write_buffer.WriteBuffer.add",
    "ثين_ثين_ذاكرة_مؤقتة": "theine.theine.Cache",
    "ثين_ثين_ذاكرة_مؤقتة_أغلق": "theine.theine.Cache.close",
    "ثين_ثين_ذاكرة_مؤقتة_إحصاءات": "theine.theine.Cache.stats",
    "ثين_ثين_ذاكرة_مؤقتة_احذف": "theine.theine.Cache.delete",
    "ثين_ثين_ذاكرة_مؤقتة_امسح": "theine.theine.Cache.clear",
    "ثين_ثين_ذاكرة_مؤقتة_جلب": "theine.theine.Cache.get",
    "ثين_ثين_ذاكرة_مؤقتة_ضبط": "theine.theine.Cache.set",
    "ثين_ثين_ذاكرة_مؤقتة_مينتينانك": "theine.theine.Cache.maintenance",
    "ثين_ثين_ذاكرة_مؤقتة_ويث_لودير": "theine.theine.Cache.with_loader",
    "ثين_ثين_شارد": "theine.theine.Shard",
    "ثين_ثين_شارد_احذف": "theine.theine.Shard.remove",
    "ثين_ثين_شارد_احذف_منتهي": "theine.theine.Shard.remove_expired",
    "ثين_ثين_شارد_امسح": "theine.theine.Shard.clear",
    "ثين_ثين_شارد_جلب": "theine.theine.Shard.get",
    "ثين_ثين_شارد_ضبط": "theine.theine.Shard.set",
    "ثين_ثين_شارد_ضبط_مدة_حياة": "theine.theine.Shard.set_ttl",
    "ثين_ثين_غلاف": "theine.theine.Wrapper",
    "ثين_ثين_مخزّن": "theine.theine.Cached",
    "ثين_ثين_مخزّن_اويتابل": "theine.theine.CachedAwaitable",
    "ثين_ثين_مخزّن_ذاكرة_مؤقتة_إحصاءات": "theine.theine.Cached.cache_stats",
    "ثين_ثين_مخزّن_مفتاح": "theine.theine.Cached.key",
    "ثين_ثين_مفتاح": "theine.theine.Key",
    "ثين_ثين_ميمويز": "theine.theine.Memoize",
    "ثين_ثين_يفينت_بيانات": "theine.theine.EventData",
    "ثين_ستريبيد_بوفير_ستريبيد_بوفير": "theine.striped_buffer.StripedBuffer",
    "ثين_ستريبيد_بوفير_ستريبيد_بوفير_أضف": "theine.striped_buffer.StripedBuffer.add",
    "ثين_موديلس_ذاكرة_مؤقتة_إحصاءات": "theine.models.CacheStats",
    "ثين_موديلس_ينتري": "theine.models.Entry",
    "ثين_وتيلس_راوند_وب_بوير_من_2": "theine.utils.round_up_power_of_2",
    "ثين_يكسيبتيونس_ينفاليد_TTL": "theine.exceptions.InvalidTTL",
}

THEINE_CONSTS = {
}

IMPORT_MODULES = ['theine', 'theine.adapters.django', 'theine.exceptions', 'theine.models', 'theine.striped_buffer', 'theine.theine', 'theine.utils', 'theine.write_buffer']
IMPORT_CHECK = r"(?<![\w.])(?:theine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

THEINE_HELP = [
    "# theine - مكتبة theine للغة APL",
]

_THEINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _theine_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in THEINE_CONSTS:
        return THEINE_CONSTS[word]
    if word in THEINE_FUNCS:
        return THEINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def THEINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _THEINE_TOKEN.sub(_theine_replace, text)
