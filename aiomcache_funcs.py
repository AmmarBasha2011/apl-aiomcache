"""مولّد تلقائياً — مكتبة aiomcache لـ APL.

مكتبة aiomcache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiomcache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOMCACHE_FUNCS = {
    "يومكاتش_بول_كونيكتيون": "aiomcache.pool.Connection",
    "يومكاتش_بول_ميمكاتش_بول": "aiomcache.pool.MemcachePool",
    "يومكاتش_بول_ميمكاتش_بول_اكوير": "aiomcache.pool.MemcachePool.acquire",
    "يومكاتش_بول_ميمكاتش_بول_امسح": "aiomcache.pool.MemcachePool.clear",
    "يومكاتش_بول_ميمكاتش_بول_حجم": "aiomcache.pool.MemcachePool.size",
    "يومكاتش_بول_ميمكاتش_بول_ريليس": "aiomcache.pool.MemcachePool.release",
    "يومكاتش_كلينت_اكوير": "aiomcache.client.acquire",
    "يومكاتش_كلينت_علم_كلينت": "aiomcache.client.FlagClient",
    "يومكاتش_كلينت_علم_كلينت_أضف": "aiomcache.client.FlagClient.add",
    "يومكاتش_كلينت_علم_كلينت_أغلق": "aiomcache.client.FlagClient.close",
    "يومكاتش_كلينت_علم_كلينت_ألحق": "aiomcache.client.FlagClient.append",
    "يومكاتش_كلينت_علم_كلينت_إحصاءات": "aiomcache.client.FlagClient.stats",
    "يومكاتش_كلينت_علم_كلينت_احذف": "aiomcache.client.FlagClient.delete",
    "يومكاتش_كلينت_علم_كلينت_بريبيند": "aiomcache.client.FlagClient.prepend",
    "يومكاتش_كلينت_علم_كلينت_تاوتش": "aiomcache.client.FlagClient.touch",
    "يومكاتش_كلينت_علم_كلينت_جلب": "aiomcache.client.FlagClient.get",
    "يومكاتش_كلينت_علم_كلينت_جيتس": "aiomcache.client.FlagClient.gets",
    "يومكاتش_كلينت_علم_كلينت_ديكر": "aiomcache.client.FlagClient.decr",
    "يومكاتش_كلينت_علم_كلينت_ريبلاك": "aiomcache.client.FlagClient.replace",
    "يومكاتش_كلينت_علم_كلينت_ضبط": "aiomcache.client.FlagClient.set",
    "يومكاتش_كلينت_علم_كلينت_فلوش_كل": "aiomcache.client.FlagClient.flush_all",
    "يومكاتش_كلينت_علم_كلينت_فيرسيون": "aiomcache.client.FlagClient.version",
    "يومكاتش_كلينت_علم_كلينت_كاس": "aiomcache.client.FlagClient.cas",
    "يومكاتش_كلينت_علم_كلينت_مولتي_جلب": "aiomcache.client.FlagClient.multi_get",
    "يومكاتش_كلينت_علم_كلينت_ينكر": "aiomcache.client.FlagClient.incr",
    "يومكاتش_كلينت_كلينت": "aiomcache.client.Client",
    "يومكاتش_يكسيبتيونس_فاليداتيون_استثناء": "aiomcache.exceptions.ValidationException",
    "يومكاتش_يكسيبتيونس_كلينت_استثناء": "aiomcache.exceptions.ClientException",
}

AIOMCACHE_CONSTS = {
    "يومكاتش_كونستانتس_NOT_FOUND": "aiomcache.constants.NOT_FOUND",
    "يومكاتش_كونستانتس_NOT_ستوريد": "aiomcache.constants.NOT_STORED",
    "يومكاتش_كونستانتس_OK": "aiomcache.constants.OK",
    "يومكاتش_كونستانتس_تاوتشيد": "aiomcache.constants.TOUCHED",
    "يومكاتش_كونستانتس_ديليتيد": "aiomcache.constants.DELETED",
    "يومكاتش_كونستانتس_ستوريد": "aiomcache.constants.STORED",
    "يومكاتش_كونستانتس_فيرسيون": "aiomcache.constants.VERSION",
    "يومكاتش_كونستانتس_يكسيستس": "aiomcache.constants.EXISTS",
}

IMPORT_MODULES = ['aiomcache', 'aiomcache.client', 'aiomcache.constants', 'aiomcache.exceptions', 'aiomcache.pool']
IMPORT_CHECK = r"(?<![\w.])(?:aiomcache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOMCACHE_HELP = [
    "# aiomcache - مكتبة aiomcache للغة APL",
]

_AIOMCACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiomcache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOMCACHE_CONSTS:
        return AIOMCACHE_CONSTS[word]
    if word in AIOMCACHE_FUNCS:
        return AIOMCACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOMCACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOMCACHE_TOKEN.sub(_aiomcache_replace, text)
