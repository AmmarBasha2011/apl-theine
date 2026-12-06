# مكتبة theine للغة APL

مكتبة theine للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `theine`.

## التثبيت

```
عمار مكتبة تحميل theine
```

أو من داخل مشروعك:

```apl
استورد theine
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `theine`، فلازم تكون متسطبة:

```
pip install theine
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 39، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة` | `theine.adapters.django.Cache` | دالة |
| `ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_أضف` | `theine.adapters.django.Cache.add` | دالة |
| `ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_احذف` | `theine.adapters.django.Cache.delete` | دالة |
| `ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_امسح` | `theine.adapters.django.Cache.clear` | دالة |
| `ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_تاوتش` | `theine.adapters.django.Cache.touch` | دالة |
| `ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_جلب` | `theine.adapters.django.Cache.get` | دالة |
| `ثين_ادابتيرس_دجانجو_ذاكرة_مؤقتة_ضبط` | `theine.adapters.django.Cache.set` | دالة |
| `ثين_اكتب_بوفير_اكتب_بوفير` | `theine.write_buffer.WriteBuffer` | دالة |
| `ثين_اكتب_بوفير_اكتب_بوفير_أضف` | `theine.write_buffer.WriteBuffer.add` | دالة |
| `ثين_ثين_ذاكرة_مؤقتة` | `theine.theine.Cache` | دالة |
| `ثين_ثين_ذاكرة_مؤقتة_أغلق` | `theine.theine.Cache.close` | دالة |
| `ثين_ثين_ذاكرة_مؤقتة_إحصاءات` | `theine.theine.Cache.stats` | دالة |
| `ثين_ثين_ذاكرة_مؤقتة_احذف` | `theine.theine.Cache.delete` | دالة |
| `ثين_ثين_ذاكرة_مؤقتة_امسح` | `theine.theine.Cache.clear` | دالة |
| `ثين_ثين_ذاكرة_مؤقتة_جلب` | `theine.theine.Cache.get` | دالة |
| `ثين_ثين_ذاكرة_مؤقتة_ضبط` | `theine.theine.Cache.set` | دالة |
| `ثين_ثين_ذاكرة_مؤقتة_مينتينانك` | `theine.theine.Cache.maintenance` | دالة |
| `ثين_ثين_ذاكرة_مؤقتة_ويث_لودير` | `theine.theine.Cache.with_loader` | دالة |
| `ثين_ثين_شارد` | `theine.theine.Shard` | دالة |
| `ثين_ثين_شارد_احذف` | `theine.theine.Shard.remove` | دالة |
| `ثين_ثين_شارد_احذف_منتهي` | `theine.theine.Shard.remove_expired` | دالة |
| `ثين_ثين_شارد_امسح` | `theine.theine.Shard.clear` | دالة |
| `ثين_ثين_شارد_جلب` | `theine.theine.Shard.get` | دالة |
| `ثين_ثين_شارد_ضبط` | `theine.theine.Shard.set` | دالة |
| `ثين_ثين_شارد_ضبط_مدة_حياة` | `theine.theine.Shard.set_ttl` | دالة |
| `ثين_ثين_غلاف` | `theine.theine.Wrapper` | دالة |
| `ثين_ثين_مخزّن` | `theine.theine.Cached` | دالة |
| `ثين_ثين_مخزّن_اويتابل` | `theine.theine.CachedAwaitable` | دالة |
| `ثين_ثين_مخزّن_ذاكرة_مؤقتة_إحصاءات` | `theine.theine.Cached.cache_stats` | دالة |
| `ثين_ثين_مخزّن_مفتاح` | `theine.theine.Cached.key` | دالة |
| `ثين_ثين_مفتاح` | `theine.theine.Key` | دالة |
| `ثين_ثين_ميمويز` | `theine.theine.Memoize` | دالة |
| `ثين_ثين_يفينت_بيانات` | `theine.theine.EventData` | دالة |
| `ثين_ستريبيد_بوفير_ستريبيد_بوفير` | `theine.striped_buffer.StripedBuffer` | دالة |
| `ثين_ستريبيد_بوفير_ستريبيد_بوفير_أضف` | `theine.striped_buffer.StripedBuffer.add` | دالة |
| `ثين_موديلس_ذاكرة_مؤقتة_إحصاءات` | `theine.models.CacheStats` | دالة |
| `ثين_موديلس_ينتري` | `theine.models.Entry` | دالة |
| `ثين_وتيلس_راوند_وب_بوير_من_2` | `theine.utils.round_up_power_of_2` | دالة |
| `ثين_يكسيبتيونس_ينفاليد_TTL` | `theine.exceptions.InvalidTTL` | دالة |
