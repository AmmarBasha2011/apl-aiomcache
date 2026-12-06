# مكتبة aiomcache للغة APL

مكتبة aiomcache للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiomcache`.

## التثبيت

```
عمار مكتبة تحميل aiomcache
```

أو من داخل مشروعك:

```apl
استورد aiomcache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiomcache`، فلازم تكون متسطبة:

```
pip install aiomcache
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 28، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يومكاتش_بول_كونيكتيون` | `aiomcache.pool.Connection` | دالة |
| `يومكاتش_بول_ميمكاتش_بول` | `aiomcache.pool.MemcachePool` | دالة |
| `يومكاتش_بول_ميمكاتش_بول_اكوير` | `aiomcache.pool.MemcachePool.acquire` | دالة |
| `يومكاتش_بول_ميمكاتش_بول_امسح` | `aiomcache.pool.MemcachePool.clear` | دالة |
| `يومكاتش_بول_ميمكاتش_بول_حجم` | `aiomcache.pool.MemcachePool.size` | دالة |
| `يومكاتش_بول_ميمكاتش_بول_ريليس` | `aiomcache.pool.MemcachePool.release` | دالة |
| `يومكاتش_كلينت_اكوير` | `aiomcache.client.acquire` | دالة |
| `يومكاتش_كلينت_علم_كلينت` | `aiomcache.client.FlagClient` | دالة |
| `يومكاتش_كلينت_علم_كلينت_أضف` | `aiomcache.client.FlagClient.add` | دالة |
| `يومكاتش_كلينت_علم_كلينت_أغلق` | `aiomcache.client.FlagClient.close` | دالة |
| `يومكاتش_كلينت_علم_كلينت_ألحق` | `aiomcache.client.FlagClient.append` | دالة |
| `يومكاتش_كلينت_علم_كلينت_إحصاءات` | `aiomcache.client.FlagClient.stats` | دالة |
| `يومكاتش_كلينت_علم_كلينت_احذف` | `aiomcache.client.FlagClient.delete` | دالة |
| `يومكاتش_كلينت_علم_كلينت_بريبيند` | `aiomcache.client.FlagClient.prepend` | دالة |
| `يومكاتش_كلينت_علم_كلينت_تاوتش` | `aiomcache.client.FlagClient.touch` | دالة |
| `يومكاتش_كلينت_علم_كلينت_جلب` | `aiomcache.client.FlagClient.get` | دالة |
| `يومكاتش_كلينت_علم_كلينت_جيتس` | `aiomcache.client.FlagClient.gets` | دالة |
| `يومكاتش_كلينت_علم_كلينت_ديكر` | `aiomcache.client.FlagClient.decr` | دالة |
| `يومكاتش_كلينت_علم_كلينت_ريبلاك` | `aiomcache.client.FlagClient.replace` | دالة |
| `يومكاتش_كلينت_علم_كلينت_ضبط` | `aiomcache.client.FlagClient.set` | دالة |
| `يومكاتش_كلينت_علم_كلينت_فلوش_كل` | `aiomcache.client.FlagClient.flush_all` | دالة |
| `يومكاتش_كلينت_علم_كلينت_فيرسيون` | `aiomcache.client.FlagClient.version` | دالة |
| `يومكاتش_كلينت_علم_كلينت_كاس` | `aiomcache.client.FlagClient.cas` | دالة |
| `يومكاتش_كلينت_علم_كلينت_مولتي_جلب` | `aiomcache.client.FlagClient.multi_get` | دالة |
| `يومكاتش_كلينت_علم_كلينت_ينكر` | `aiomcache.client.FlagClient.incr` | دالة |
| `يومكاتش_كلينت_كلينت` | `aiomcache.client.Client` | دالة |
| `يومكاتش_يكسيبتيونس_فاليداتيون_استثناء` | `aiomcache.exceptions.ValidationException` | دالة |
| `يومكاتش_يكسيبتيونس_كلينت_استثناء` | `aiomcache.exceptions.ClientException` | دالة |
| `يومكاتش_كونستانتس_NOT_FOUND` | `aiomcache.constants.NOT_FOUND` | ثابت |
| `يومكاتش_كونستانتس_NOT_ستوريد` | `aiomcache.constants.NOT_STORED` | ثابت |
| `يومكاتش_كونستانتس_OK` | `aiomcache.constants.OK` | ثابت |
| `يومكاتش_كونستانتس_تاوتشيد` | `aiomcache.constants.TOUCHED` | ثابت |
| `يومكاتش_كونستانتس_ديليتيد` | `aiomcache.constants.DELETED` | ثابت |
| `يومكاتش_كونستانتس_ستوريد` | `aiomcache.constants.STORED` | ثابت |
| `يومكاتش_كونستانتس_فيرسيون` | `aiomcache.constants.VERSION` | ثابت |
| `يومكاتش_كونستانتس_يكسيستس` | `aiomcache.constants.EXISTS` | ثابت |
