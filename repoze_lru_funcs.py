"""مولّد تلقائياً — مكتبة repoze_lru لـ APL.

مكتبة repoze للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية repoze، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REPOZE_LRU_FUNCS = {
    "ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة": "repoze.lru.LRUCache",
    "ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_امسح": "repoze.lru.LRUCache.clear",
    "ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_بوت": "repoze.lru.LRUCache.put",
    "ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_جلب": "repoze.lru.LRUCache.get",
    "ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_ينفاليدات": "repoze.lru.LRUCache.invalidate",
    "ريبوز_الأقل_حديثاً_الأقل_حديثاً_ذاكرة_مؤقتة": "repoze.lru.lru_cache",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة": "repoze.lru.Cache",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_أقصى_حجم_ريكويريد": "repoze.lru.CacheMaxsizeRequired",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_الريدي_ين_وس": "repoze.lru.CacheAlreadyInUse",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_امسح": "repoze.lru.Cache.clear",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_بوت": "repoze.lru.Cache.put",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_جلب": "repoze.lru.Cache.get",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_حجم_موست_بي_جريتير_ثان_زيرو": "repoze.lru.CacheSizeMustBeGreaterThanZero",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير": "repoze.lru.CacheMaker",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_امسح": "repoze.lru.CacheMaker.clear",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_لروكاتش": "repoze.lru.CacheMaker.lrucache",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_ميمويزيد": "repoze.lru.CacheMaker.memoized",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_يكسبيرينج_لروكاتش": "repoze.lru.CacheMaker.expiring_lrucache",
    "ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ينفاليدات": "repoze.lru.Cache.invalidate",
    "ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة": "repoze.lru.UnboundedCache",
    "ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_امسح": "repoze.lru.UnboundedCache.clear",
    "ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_بوت": "repoze.lru.UnboundedCache.put",
    "ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_جلب": "repoze.lru.UnboundedCache.get",
    "ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_ينفاليدات": "repoze.lru.UnboundedCache.invalidate",
    "ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة": "repoze.lru.ExpiringLRUCache",
    "ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_امسح": "repoze.lru.ExpiringLRUCache.clear",
    "ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_بوت": "repoze.lru.ExpiringLRUCache.put",
    "ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_جلب": "repoze.lru.ExpiringLRUCache.get",
    "ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_ينفاليدات": "repoze.lru.ExpiringLRUCache.invalidate",
}

REPOZE_LRU_CONSTS = {
}

IMPORT_MODULES = ['repoze', 'repoze.lru']
IMPORT_CHECK = r"(?<![\w.])(?:repoze)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REPOZE_LRU_HELP = [
    "# repoze_lru - مكتبة repoze للغة APL",
]

_REPOZE_LRU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _repoze_lru_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REPOZE_LRU_CONSTS:
        return REPOZE_LRU_CONSTS[word]
    if word in REPOZE_LRU_FUNCS:
        return REPOZE_LRU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REPOZE_LRU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REPOZE_LRU_TOKEN.sub(_repoze_lru_replace, text)
