Last updated: 2026-12-04

# مكتبة repoze_lru للغة APL

مكتبة repoze للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `repoze`.

## التثبيت

```
عمار مكتبة تحميل repoze_lru
```

أو من داخل مشروعك:

```apl
استورد repoze
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `repoze`، فلازم تكون متسطبة:

```
pip install repoze-lru
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 29، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة` | `repoze.lru.LRUCache` | دالة |
| `ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_امسح` | `repoze.lru.LRUCache.clear` | دالة |
| `ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_بوت` | `repoze.lru.LRUCache.put` | دالة |
| `ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_جلب` | `repoze.lru.LRUCache.get` | دالة |
| `ريبوز_الأقل_حديثاً_LRU_ذاكرة_مؤقتة_ينفاليدات` | `repoze.lru.LRUCache.invalidate` | دالة |
| `ريبوز_الأقل_حديثاً_الأقل_حديثاً_ذاكرة_مؤقتة` | `repoze.lru.lru_cache` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة` | `repoze.lru.Cache` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_أقصى_حجم_ريكويريد` | `repoze.lru.CacheMaxsizeRequired` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_الريدي_ين_وس` | `repoze.lru.CacheAlreadyInUse` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_امسح` | `repoze.lru.Cache.clear` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_بوت` | `repoze.lru.Cache.put` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_جلب` | `repoze.lru.Cache.get` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_حجم_موست_بي_جريتير_ثان_زيرو` | `repoze.lru.CacheSizeMustBeGreaterThanZero` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير` | `repoze.lru.CacheMaker` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_امسح` | `repoze.lru.CacheMaker.clear` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_لروكاتش` | `repoze.lru.CacheMaker.lrucache` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_ميمويزيد` | `repoze.lru.CacheMaker.memoized` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ماكير_يكسبيرينج_لروكاتش` | `repoze.lru.CacheMaker.expiring_lrucache` | دالة |
| `ريبوز_الأقل_حديثاً_ذاكرة_مؤقتة_ينفاليدات` | `repoze.lru.Cache.invalidate` | دالة |
| `ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة` | `repoze.lru.UnboundedCache` | دالة |
| `ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_امسح` | `repoze.lru.UnboundedCache.clear` | دالة |
| `ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_بوت` | `repoze.lru.UnboundedCache.put` | دالة |
| `ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_جلب` | `repoze.lru.UnboundedCache.get` | دالة |
| `ريبوز_الأقل_حديثاً_ونباونديد_ذاكرة_مؤقتة_ينفاليدات` | `repoze.lru.UnboundedCache.invalidate` | دالة |
| `ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة` | `repoze.lru.ExpiringLRUCache` | دالة |
| `ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_امسح` | `repoze.lru.ExpiringLRUCache.clear` | دالة |
| `ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_بوت` | `repoze.lru.ExpiringLRUCache.put` | دالة |
| `ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_جلب` | `repoze.lru.ExpiringLRUCache.get` | دالة |
| `ريبوز_الأقل_حديثاً_يكسبيرينج_LRU_ذاكرة_مؤقتة_ينفاليدات` | `repoze.lru.ExpiringLRUCache.invalidate` | دالة |
