Last updated: 2026-12-04

# مكتبة bracex للغة APL

مكتبة bracex للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bracex`.

## التثبيت

```
عمار مكتبة تحميل bracex
```

أو من داخل مشروعك:

```apl
استورد bracex
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bracex`، فلازم تكون متسطبة:

```
pip install bracex
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 32، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `براسيكس_سينتينيل` | `bracex.Sentinel` | دالة |
| `براسيكس_صحيح_64` | `bracex.int64` | دالة |
| `براسيكس_نص_تكرار` | `bracex.StringIter` | دالة |
| `براسيكس_نص_تكرار_ادفانك` | `bracex.StringIter.advance` | دالة |
| `براسيكس_نص_تكرار_بريفياوس` | `bracex.StringIter.previous` | دالة |
| `براسيكس_نص_تكرار_ريويند` | `bracex.StringIter.rewind` | دالة |
| `براسيكس_نص_تكرار_طابق` | `bracex.StringIter.match` | دالة |
| `براسيكس_نص_تكرار_يتيرنيكست` | `bracex.StringIter.iternext` | دالة |
| `براسيكس_يكسباند` | `bracex.expand` | دالة |
| `براسيكس_يكسباند_2` | `bracex.iexpand` | دالة |
| `براسيكس_يكسباند_براك` | `bracex.ExpandBrace` | دالة |
| `براسيكس_يكسباند_براك_اكاونت` | `bracex.ExpandBrace.account` | دالة |
| `براسيكس_يكسباند_براك_جلب_تسلسل` | `bracex.ExpandBrace.get_sequence` | دالة |
| `براسيكس_يكسباند_براك_جلب_حرف_مدى` | `bracex.ExpandBrace.get_char_range` | دالة |
| `براسيكس_يكسباند_براك_جلب_صحيح_مدى` | `bracex.ExpandBrace.get_int_range` | دالة |
| `براسيكس_يكسباند_براك_جلب_ليتيرالس` | `bracex.ExpandBrace.get_literals` | دالة |
| `براسيكس_يكسباند_براك_جلب_مدى` | `bracex.ExpandBrace.get_range` | دالة |
| `براسيكس_يكسباند_براك_جلب_يسكاب` | `bracex.ExpandBrace.get_escape` | دالة |
| `براسيكس_يكسباند_براك_ريليس_يكسباندينج` | `bracex.ExpandBrace.release_expanding` | دالة |
| `براسيكس_يكسباند_براك_سطّح` | `bracex.ExpandBrace.flatten` | دالة |
| `براسيكس_يكسباند_براك_سكان_جمّع` | `bracex.ExpandBrace.scan_group` | دالة |
| `براسيكس_يكسباند_براك_سكواش` | `bracex.ExpandBrace.squash` | دالة |
| `براسيكس_يكسباند_براك_سلسلة` | `bracex.ExpandBrace.chain` | دالة |
| `براسيكس_يكسباند_براك_ضبط_يكسباندينج` | `bracex.ExpandBrace.set_expanding` | دالة |
| `براسيكس_يكسباند_براك_فورمات_قيم` | `bracex.ExpandBrace.format_values` | دالة |
| `براسيكس_يكسباند_براك_لوكس_ليك_تسلسل` | `bracex.ExpandBrace.looks_like_sequence` | دالة |
| `براسيكس_يكسباند_براك_ليتيرال_نص` | `bracex.ExpandBrace.literal_text` | دالة |
| `براسيكس_يكسباند_براك_هل_يكسباندينج` | `bracex.ExpandBrace.is_expanding` | دالة |
| `براسيكس_يكسباند_براك_يكسباند` | `bracex.ExpandBrace.expand` | دالة |
| `براسيكس_يكسباند_براك_يكسباند_نص` | `bracex.ExpandBrace.expand_str` | دالة |
| `براسيكس_يكسباند_براك_يكسباند_يسولاتيد` | `bracex.ExpandBrace.expand_isolated` | دالة |
| `براسيكس_يكسبانسيون_حد_استثناء` | `bracex.ExpansionLimitException` | دالة |
| `براسيكس_EMPTY` | `bracex.EMPTY` | ثابت |
| `براسيكس_MAX_INT_64` | `bracex.MAX_INT_64` | ثابت |
| `براسيكس_MAX_NEG_INT_64` | `bracex.MAX_NEG_INT_64` | ثابت |
| `براسيكس_افتراضي_LIMIT` | `bracex.DEFAULT_LIMIT` | ثابت |
