# مكتبة coqpit_config للغة APL

مكتبة coqpit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `coqpit`.

## التثبيت

```
عمار مكتبة تحميل coqpit_config
```

أو من داخل مشروعك:

```apl
استورد coqpit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `coqpit`، فلازم تكون متسطبة:

```
pip install coqpit-config
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 25، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوقبيت_كوقبيت_تشيك_ارجومينت` | `coqpit.coqpit.check_argument` | دالة |
| `كوقبيت_كوقبيت_سيرياليزابل` | `coqpit.coqpit.Serializable` | دالة |
| `كوقبيت_كوقبيت_سيرياليزابل_إلى_قاموس` | `coqpit.coqpit.Serializable.to_dict` | دالة |
| `كوقبيت_كوقبيت_سيرياليزابل_ديسيرياليز` | `coqpit.coqpit.Serializable.deserialize` | دالة |
| `كوقبيت_كوقبيت_سيرياليزابل_ديسيرياليز_يموتابل` | `coqpit.coqpit.Serializable.deserialize_immutable` | دالة |
| `كوقبيت_كوقبيت_سيرياليزابل_سيرياليز` | `coqpit.coqpit.Serializable.serialize` | دالة |
| `كوقبيت_كوقبيت_سيرياليزابل_فاليدات` | `coqpit.coqpit.Serializable.validate` | دالة |
| `كوقبيت_كوقبيت_كوقبيت` | `coqpit.coqpit.Coqpit` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_إلى_جسون` | `coqpit.coqpit.Coqpit.to_json` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_إلى_قاموس` | `coqpit.coqpit.Coqpit.to_dict` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_انسخ` | `coqpit.coqpit.Coqpit.copy` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_بارس_ارجس` | `coqpit.coqpit.Coqpit.parse_args` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_بارس_كنون_ارجس` | `coqpit.coqpit.Coqpit.parse_known_args` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_برينت` | `coqpit.coqpit.Coqpit.pprint` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_تشيك_قيم` | `coqpit.coqpit.Coqpit.check_values` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_جديد_فروم_قاموس` | `coqpit.coqpit.Coqpit.new_from_dict` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_جلب` | `coqpit.coqpit.Coqpit.get` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_حدّث` | `coqpit.coqpit.Coqpit.update` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_حمّل_جسون` | `coqpit.coqpit.Coqpit.load_json` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_ساف_جسون` | `coqpit.coqpit.Coqpit.save_json` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_عناصر` | `coqpit.coqpit.Coqpit.items` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_فروم_قاموس` | `coqpit.coqpit.Coqpit.from_dict` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_يملك` | `coqpit.coqpit.Coqpit.has` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_ينيت_ارجبارس` | `coqpit.coqpit.Coqpit.init_argparse` | دالة |
| `كوقبيت_كوقبيت_كوقبيت_ينيت_فروم_ارجبارس` | `coqpit.coqpit.Coqpit.init_from_argparse` | دالة |
| `كوقبيت_كوقبيت_TYPE_تشيكينج` | `coqpit.coqpit.TYPE_CHECKING` | ثابت |
| `كوقبيت_كوقبيت_ميسينج` | `coqpit.coqpit.MISSING` | ثابت |
| `كوقبيت_ميسينج` | `coqpit.MISSING` | ثابت |
