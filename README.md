Last updated: 2026-12-07

# مكتبة pytest_factoryboy للغة APL

مكتبة pytest_factoryboy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_factoryboy`.

## التثبيت

```
عمار مكتبة تحميل pytest_factoryboy
```

أو من داخل مشروعك:

```apl
استورد pytest_factoryboy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_factoryboy`، فلازم تكون متسطبة:

```
pip install pytest-factoryboy
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 38، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_فاكتوريبوي_بلوجين_بيتيست_ادهوكس` | `pytest_factoryboy.plugin.pytest_addhooks` | دالة |
| `بيتيست_فاكتوريبوي_بلوجين_بيتيست_جينيرات_تيستس` | `pytest_factoryboy.plugin.pytest_generate_tests` | دالة |
| `بيتيست_فاكتوريبوي_بلوجين_بيتيست_رونتيست_استدعاء` | `pytest_factoryboy.plugin.pytest_runtest_call` | دالة |
| `بيتيست_فاكتوريبوي_بلوجين_دورة_ديتيكتيد` | `pytest_factoryboy.plugin.CycleDetected` | دالة |
| `بيتيست_فاكتوريبوي_بلوجين_ريكويست` | `pytest_factoryboy.plugin.Request` | دالة |
| `بيتيست_فاكتوريبوي_بلوجين_ريكويست_بعد_بوستجينيراتيون` | `pytest_factoryboy.plugin.Request.after_postgeneration` | دالة |
| `بيتيست_فاكتوريبوي_بلوجين_ريكويست_جلب_ديبس` | `pytest_factoryboy.plugin.Request.get_deps` | دالة |
| `بيتيست_فاكتوريبوي_بلوجين_ريكويست_جلب_كورينت_ديبس` | `pytest_factoryboy.plugin.Request.get_current_deps` | دالة |
| `بيتيست_فاكتوريبوي_بلوجين_ريكويست_ديفير` | `pytest_factoryboy.plugin.Request.defer` | دالة |
| `بيتيست_فاكتوريبوي_بلوجين_ريكويست_يفالوات` | `pytest_factoryboy.plugin.Request.evaluate` | دالة |
| `بيتيست_فاكتوريبوي_بلوجين_ريكويست_يكسيكوت` | `pytest_factoryboy.plugin.Request.execute` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_إنشاء_فيكستور_ويث_ريلاتيد` | `pytest_factoryboy.fixture.create_fixture_with_related` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_اتر_فيكستور` | `pytest_factoryboy.fixture.attr_fixture` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_بوكس` | `pytest_factoryboy.fixture.Box` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_جلب_ديبس` | `pytest_factoryboy.fixture.get_deps` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_جلب_فاكتوري_اسم` | `pytest_factoryboy.fixture.get_factory_name` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_جلب_كالير_لوكالس` | `pytest_factoryboy.fixture.get_caller_locals` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_جلب_موديل_اسم` | `pytest_factoryboy.fixture.get_model_name` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_جينيرات_فيكستوريس` | `pytest_factoryboy.fixture.generate_fixtures` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_ديسابل_ميثود` | `pytest_factoryboy.fixture.disable_method` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_ديفيريد_فونكتيون` | `pytest_factoryboy.fixture.DeferredFunction` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_ريجيستير` | `pytest_factoryboy.fixture.register` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_سوبفاكتوري_فيكستور` | `pytest_factoryboy.fixture.subfactory_fixture` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_فاكتوري_فيكستور` | `pytest_factoryboy.fixture.factory_fixture` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_كسول_فيكستور` | `pytest_factoryboy.fixture.LazyFixture` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_كسول_فيكستور_يفالوات` | `pytest_factoryboy.fixture.LazyFixture.evaluate` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_ماك_ديفيريد_بوستجين` | `pytest_factoryboy.fixture.make_deferred_postgen` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_ماك_ديفيريد_ريلاتيد` | `pytest_factoryboy.fixture.make_deferred_related` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_ماك_ديكلاراتيون_فيكستوريديف` | `pytest_factoryboy.fixture.make_declaration_fixturedef` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_موديل_فيكستور` | `pytest_factoryboy.fixture.model_fixture` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_ناميد_موديل` | `pytest_factoryboy.fixture.named_model` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_نوب` | `pytest_factoryboy.fixture.noop` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_يفالوات` | `pytest_factoryboy.fixture.evaluate` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_ينجيكت_ينتو_كالير` | `pytest_factoryboy.fixture.inject_into_caller` | دالة |
| `بيتيست_فاكتوريبوي_فيكستوريجين_إنشاء_فيكستور` | `pytest_factoryboy.fixturegen.create_fixture` | دالة |
| `بيتيست_فاكتوريبوي_فيكستوريجين_وسيفيكستوريس` | `pytest_factoryboy.fixturegen.usefixtures` | دالة |
| `بيتيست_فاكتوريبوي_كومبات_جيتفيكستوريديفس` | `pytest_factoryboy.compat.getfixturedefs` | دالة |
| `بيتيست_فاكتوريبوي_هوكس_بيتيست_فاكتوريبوي_دون` | `pytest_factoryboy.hooks.pytest_factoryboy_done` | دالة |
| `بيتيست_فاكتوريبوي_فيكستور_TYPE_تشيكينج` | `pytest_factoryboy.fixture.TYPE_CHECKING` | ثابت |
| `بيتيست_فاكتوريبوي_فيكستور_سيباراتور` | `pytest_factoryboy.fixture.SEPARATOR` | ثابت |
| `بيتيست_فاكتوريبوي_هوكس_TYPE_تشيكينج` | `pytest_factoryboy.hooks.TYPE_CHECKING` | ثابت |
