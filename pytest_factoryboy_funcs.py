"""مولّد تلقائياً — مكتبة pytest_factoryboy لـ APL.

مكتبة pytest_factoryboy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_factoryboy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_FACTORYBOY_FUNCS = {
    "بيتيست_فاكتوريبوي_بلوجين_بيتيست_ادهوكس": "pytest_factoryboy.plugin.pytest_addhooks",
    "بيتيست_فاكتوريبوي_بلوجين_بيتيست_جينيرات_تيستس": "pytest_factoryboy.plugin.pytest_generate_tests",
    "بيتيست_فاكتوريبوي_بلوجين_بيتيست_رونتيست_استدعاء": "pytest_factoryboy.plugin.pytest_runtest_call",
    "بيتيست_فاكتوريبوي_بلوجين_دورة_ديتيكتيد": "pytest_factoryboy.plugin.CycleDetected",
    "بيتيست_فاكتوريبوي_بلوجين_ريكويست": "pytest_factoryboy.plugin.Request",
    "بيتيست_فاكتوريبوي_بلوجين_ريكويست_بعد_بوستجينيراتيون": "pytest_factoryboy.plugin.Request.after_postgeneration",
    "بيتيست_فاكتوريبوي_بلوجين_ريكويست_جلب_ديبس": "pytest_factoryboy.plugin.Request.get_deps",
    "بيتيست_فاكتوريبوي_بلوجين_ريكويست_جلب_كورينت_ديبس": "pytest_factoryboy.plugin.Request.get_current_deps",
    "بيتيست_فاكتوريبوي_بلوجين_ريكويست_ديفير": "pytest_factoryboy.plugin.Request.defer",
    "بيتيست_فاكتوريبوي_بلوجين_ريكويست_يفالوات": "pytest_factoryboy.plugin.Request.evaluate",
    "بيتيست_فاكتوريبوي_بلوجين_ريكويست_يكسيكوت": "pytest_factoryboy.plugin.Request.execute",
    "بيتيست_فاكتوريبوي_فيكستور_إنشاء_فيكستور_ويث_ريلاتيد": "pytest_factoryboy.fixture.create_fixture_with_related",
    "بيتيست_فاكتوريبوي_فيكستور_اتر_فيكستور": "pytest_factoryboy.fixture.attr_fixture",
    "بيتيست_فاكتوريبوي_فيكستور_بوكس": "pytest_factoryboy.fixture.Box",
    "بيتيست_فاكتوريبوي_فيكستور_جلب_ديبس": "pytest_factoryboy.fixture.get_deps",
    "بيتيست_فاكتوريبوي_فيكستور_جلب_فاكتوري_اسم": "pytest_factoryboy.fixture.get_factory_name",
    "بيتيست_فاكتوريبوي_فيكستور_جلب_كالير_لوكالس": "pytest_factoryboy.fixture.get_caller_locals",
    "بيتيست_فاكتوريبوي_فيكستور_جلب_موديل_اسم": "pytest_factoryboy.fixture.get_model_name",
    "بيتيست_فاكتوريبوي_فيكستور_جينيرات_فيكستوريس": "pytest_factoryboy.fixture.generate_fixtures",
    "بيتيست_فاكتوريبوي_فيكستور_ديسابل_ميثود": "pytest_factoryboy.fixture.disable_method",
    "بيتيست_فاكتوريبوي_فيكستور_ديفيريد_فونكتيون": "pytest_factoryboy.fixture.DeferredFunction",
    "بيتيست_فاكتوريبوي_فيكستور_ريجيستير": "pytest_factoryboy.fixture.register",
    "بيتيست_فاكتوريبوي_فيكستور_سوبفاكتوري_فيكستور": "pytest_factoryboy.fixture.subfactory_fixture",
    "بيتيست_فاكتوريبوي_فيكستور_فاكتوري_فيكستور": "pytest_factoryboy.fixture.factory_fixture",
    "بيتيست_فاكتوريبوي_فيكستور_كسول_فيكستور": "pytest_factoryboy.fixture.LazyFixture",
    "بيتيست_فاكتوريبوي_فيكستور_كسول_فيكستور_يفالوات": "pytest_factoryboy.fixture.LazyFixture.evaluate",
    "بيتيست_فاكتوريبوي_فيكستور_ماك_ديفيريد_بوستجين": "pytest_factoryboy.fixture.make_deferred_postgen",
    "بيتيست_فاكتوريبوي_فيكستور_ماك_ديفيريد_ريلاتيد": "pytest_factoryboy.fixture.make_deferred_related",
    "بيتيست_فاكتوريبوي_فيكستور_ماك_ديكلاراتيون_فيكستوريديف": "pytest_factoryboy.fixture.make_declaration_fixturedef",
    "بيتيست_فاكتوريبوي_فيكستور_موديل_فيكستور": "pytest_factoryboy.fixture.model_fixture",
    "بيتيست_فاكتوريبوي_فيكستور_ناميد_موديل": "pytest_factoryboy.fixture.named_model",
    "بيتيست_فاكتوريبوي_فيكستور_نوب": "pytest_factoryboy.fixture.noop",
    "بيتيست_فاكتوريبوي_فيكستور_يفالوات": "pytest_factoryboy.fixture.evaluate",
    "بيتيست_فاكتوريبوي_فيكستور_ينجيكت_ينتو_كالير": "pytest_factoryboy.fixture.inject_into_caller",
    "بيتيست_فاكتوريبوي_فيكستوريجين_إنشاء_فيكستور": "pytest_factoryboy.fixturegen.create_fixture",
    "بيتيست_فاكتوريبوي_فيكستوريجين_وسيفيكستوريس": "pytest_factoryboy.fixturegen.usefixtures",
    "بيتيست_فاكتوريبوي_كومبات_جيتفيكستوريديفس": "pytest_factoryboy.compat.getfixturedefs",
    "بيتيست_فاكتوريبوي_هوكس_بيتيست_فاكتوريبوي_دون": "pytest_factoryboy.hooks.pytest_factoryboy_done",
}

PYTEST_FACTORYBOY_CONSTS = {
    "بيتيست_فاكتوريبوي_فيكستور_TYPE_تشيكينج": "pytest_factoryboy.fixture.TYPE_CHECKING",
    "بيتيست_فاكتوريبوي_فيكستور_سيباراتور": "pytest_factoryboy.fixture.SEPARATOR",
    "بيتيست_فاكتوريبوي_هوكس_TYPE_تشيكينج": "pytest_factoryboy.hooks.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_factoryboy', 'pytest_factoryboy.compat', 'pytest_factoryboy.fixture', 'pytest_factoryboy.fixturegen', 'pytest_factoryboy.hooks', 'pytest_factoryboy.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_factoryboy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_FACTORYBOY_HELP = [
    "# pytest_factoryboy - مكتبة pytest_factoryboy للغة APL",
]

_PYTEST_FACTORYBOY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_factoryboy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_FACTORYBOY_CONSTS:
        return PYTEST_FACTORYBOY_CONSTS[word]
    if word in PYTEST_FACTORYBOY_FUNCS:
        return PYTEST_FACTORYBOY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_FACTORYBOY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_FACTORYBOY_TOKEN.sub(_pytest_factoryboy_replace, text)
