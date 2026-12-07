"""مولّد تلقائياً — مكتبة featomic لـ APL.

مكتبة featomic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية featomic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FEATOMIC_FUNCS = {
    "فيتوميك_باسيس_تينسور_ضرب": "featomic.basis.TensorProduct",
    "فيتوميك_باسيس_تينسور_ضرب_انجولار_تشانيلس": "featomic.basis.TensorProduct.angular_channels",
    "فيتوميك_باسيس_تينسور_ضرب_جلب_هيبيرس": "featomic.basis.TensorProduct.get_hypers",
    "فيتوميك_باسيس_تينسور_ضرب_راديال_باسيس": "featomic.basis.TensorProduct.radial_basis",
    "فيتوميك_باسيس_جتو": "featomic.basis.Gto",
    "فيتوميك_باسيس_جتو_جلب_هيبيرس": "featomic.basis.Gto.get_hypers",
    "فيتوميك_باسيس_جتو_كومبوت_بريميتيف": "featomic.basis.Gto.compute_primitive",
    "فيتوميك_باسيس_راديال_باسيس": "featomic.basis.RadialBasis",
    "فيتوميك_باسيس_راديال_باسيس_جلب_هيبيرس": "featomic.basis.RadialBasis.get_hypers",
    "فيتوميك_باسيس_راديال_باسيس_فينيت_ديفيرينسيس_ديريفاتيف": "featomic.basis.RadialBasis.finite_differences_derivative",
    "فيتوميك_باسيس_راديال_باسيس_كومبوت": "featomic.basis.RadialBasis.compute",
    "فيتوميك_باسيس_راديال_باسيس_كومبوت_بريميتيف": "featomic.basis.RadialBasis.compute_primitive",
    "فيتوميك_باسيس_سفيريكال_بيسيل": "featomic.basis.SphericalBessel",
    "فيتوميك_باسيس_سفيريكال_بيسيل_كومبوت_بريميتيف": "featomic.basis.SphericalBessel.compute_primitive",
    "فيتوميك_باسيس_لابلاسيان_يجينستات": "featomic.basis.LaplacianEigenstate",
    "فيتوميك_باسيس_لابلاسيان_يجينستات_انجولار_تشانيلس": "featomic.basis.LaplacianEigenstate.angular_channels",
    "فيتوميك_باسيس_لابلاسيان_يجينستات_جلب_هيبيرس": "featomic.basis.LaplacianEigenstate.get_hypers",
    "فيتوميك_باسيس_لابلاسيان_يجينستات_راديال_باسيس": "featomic.basis.LaplacianEigenstate.radial_basis",
    "فيتوميك_باسيس_مونوميالس": "featomic.basis.Monomials",
    "فيتوميك_باسيس_مونوميالس_كومبوت_بريميتيف": "featomic.basis.Monomials.compute_primitive",
    "فيتوميك_باسيس_يكسبانسيون_باسيس": "featomic.basis.ExpansionBasis",
    "فيتوميك_باسيس_يكسبانسيون_باسيس_انجولار_تشانيلس": "featomic.basis.ExpansionBasis.angular_channels",
    "فيتوميك_باسيس_يكسبانسيون_باسيس_جلب_هيبيرس": "featomic.basis.ExpansionBasis.get_hypers",
    "فيتوميك_باسيس_يكسبانسيون_باسيس_راديال_باسيس": "featomic.basis.ExpansionBasis.radial_basis",
    "فيتوميك_باسيس_يكسبليسيت": "featomic.basis.Explicit",
    "فيتوميك_باسيس_يكسبليسيت_انجولار_تشانيلس": "featomic.basis.Explicit.angular_channels",
    "فيتوميك_باسيس_يكسبليسيت_جلب_هيبيرس": "featomic.basis.Explicit.get_hypers",
    "فيتوميك_باسيس_يكسبليسيت_راديال_باسيس": "featomic.basis.Explicit.radial_basis",
    "فيتوميك_بروفيلينج_بروفيلير": "featomic.profiling.Profiler",
    "فيتوميك_بروفيلينج_بروفيلير_اس_تابل": "featomic.profiling.Profiler.as_table",
    "فيتوميك_بروفيلينج_بروفيلير_اس_جسون": "featomic.profiling.Profiler.as_json",
    "فيتوميك_بروفيلينج_بروفيلير_اس_شورت_تابل": "featomic.profiling.Profiler.as_short_table",
    "فيتوميك_دينسيتي_اتوميك_دينسيتي": "featomic.density.AtomicDensity",
    "فيتوميك_دينسيتي_اتوميك_دينسيتي_جلب_هيبيرس": "featomic.density.AtomicDensity.get_hypers",
    "فيتوميك_دينسيتي_اتوميك_دينسيتي_كومبوت": "featomic.density.AtomicDensity.compute",
    "فيتوميك_دينسيتي_جاوسيان": "featomic.density.Gaussian",
    "فيتوميك_دينسيتي_جاوسيان_جلب_هيبيرس": "featomic.density.Gaussian.get_hypers",
    "فيتوميك_دينسيتي_جاوسيان_كومبوت": "featomic.density.Gaussian.compute",
    "فيتوميك_دينسيتي_ديراك_فرق": "featomic.density.DiracDelta",
    "فيتوميك_دينسيتي_ديراك_فرق_جلب_هيبيرس": "featomic.density.DiracDelta.get_hypers",
    "فيتوميك_دينسيتي_ديراك_فرق_كومبوت": "featomic.density.DiracDelta.compute",
    "فيتوميك_دينسيتي_راديال_سكالينج": "featomic.density.RadialScaling",
    "فيتوميك_دينسيتي_راديال_سكالينج_جلب_هيبيرس": "featomic.density.RadialScaling.get_hypers",
    "فيتوميك_دينسيتي_راديال_سكالينج_كومبوت": "featomic.density.RadialScaling.compute",
    "فيتوميك_دينسيتي_سميريد_بوير_لاو": "featomic.density.SmearedPowerLaw",
    "فيتوميك_دينسيتي_سميريد_بوير_لاو_جلب_هيبيرس": "featomic.density.SmearedPowerLaw.get_hypers",
    "فيتوميك_دينسيتي_سميريد_بوير_لاو_كومبوت": "featomic.density.SmearedPowerLaw.compute",
    "فيتوميك_دينسيتي_ويلات_2018": "featomic.density.Willatt2018",
    "فيتوميك_دينسيتي_ويلات_2018_جلب_هيبيرس": "featomic.density.Willatt2018.get_hypers",
    "فيتوميك_دينسيتي_ويلات_2018_كومبوت": "featomic.density.Willatt2018.compute",
    "فيتوميك_سبلينيس_سبلين": "featomic.splines.Spline",
    "فيتوميك_سبلينيس_سبلين_أضف_بوينتس": "featomic.splines.Spline.add_points",
    "فيتوميك_سبلينيس_سبلين_كومبوت": "featomic.splines.Spline.compute",
    "فيتوميك_سبلينيس_سبلين_ويث_اكوراسي": "featomic.splines.Spline.with_accuracy",
    "فيتوميك_سبلينيس_سبلينيد_راديال_باسيس": "featomic.splines.SplinedRadialBasis",
    "فيتوميك_سبلينيس_سبلينيد_راديال_باسيس_جلب_هيبيرس": "featomic.splines.SplinedRadialBasis.get_hypers",
    "فيتوميك_سبلينيس_سبلينيد_راديال_باسيس_كومبوت_بريميتيف": "featomic.splines.SplinedRadialBasis.compute_primitive",
    "فيتوميك_سبلينيس_سوب_سبلينير": "featomic.splines.SoapSpliner",
    "فيتوميك_سبلينيس_سوب_سبلينير_جلب_هيبيرس": "featomic.splines.SoapSpliner.get_hypers",
    "فيتوميك_سبلينيس_لود_سبلينير": "featomic.splines.LodeSpliner",
    "فيتوميك_سبلينيس_لود_سبلينير_جلب_هيبيرس": "featomic.splines.LodeSpliner.get_hypers",
    "فيتوميك_ستاتوس_آخر_خطأ": "featomic.status.last_error",
    "فيتوميك_ستاتوس_فيتوميك_خطأ": "featomic.status.FeatomicError",
    "فيتوميك_سجل_افتراضي_تسجيل_رد_نداء": "featomic.log.default_logging_callback",
    "فيتوميك_سجل_ضبط_تسجيل_رد_نداء": "featomic.log.set_logging_callback",
    "فيتوميك_سيستيمس_أساس_سيستيم_أساس": "featomic.systems.base.SystemBase",
    "فيتوميك_سيستيمس_أساس_سيستيم_أساس_أزواج": "featomic.systems.base.SystemBase.pairs",
    "فيتوميك_سيستيمس_أساس_سيستيم_أساس_أزواج_كونتينينج": "featomic.systems.base.SystemBase.pairs_containing",
    "فيتوميك_سيستيمس_أساس_سيستيم_أساس_أنواع": "featomic.systems.base.SystemBase.types",
    "فيتوميك_سيستيمس_أساس_سيستيم_أساس_بوسيتيونس": "featomic.systems.base.SystemBase.positions",
    "فيتوميك_سيستيمس_أساس_سيستيم_أساس_حجم": "featomic.systems.base.SystemBase.size",
    "فيتوميك_سيستيمس_أساس_سيستيم_أساس_سيل": "featomic.systems.base.SystemBase.cell",
    "فيتوميك_سيستيمس_أساس_سيستيم_أساس_كومبوت_نيغبورس": "featomic.systems.base.SystemBase.compute_neighbors",
    "فيتوميك_سيستيمس_أساس_كاتش_يكسيبتيونس": "featomic.systems.base.catch_exceptions",
    "فيتوميك_سيستيمس_اس_اس_سيستيم": "featomic.systems.ase.AseSystem",
    "فيتوميك_سيستيمس_اس_اس_سيستيم_أزواج": "featomic.systems.ase.AseSystem.pairs",
    "فيتوميك_سيستيمس_اس_اس_سيستيم_أزواج_كونتينينج": "featomic.systems.ase.AseSystem.pairs_containing",
    "فيتوميك_سيستيمس_اس_اس_سيستيم_أنواع": "featomic.systems.ase.AseSystem.types",
    "فيتوميك_سيستيمس_اس_اس_سيستيم_بوسيتيونس": "featomic.systems.ase.AseSystem.positions",
    "فيتوميك_سيستيمس_اس_اس_سيستيم_حجم": "featomic.systems.ase.AseSystem.size",
    "فيتوميك_سيستيمس_اس_اس_سيستيم_سيل": "featomic.systems.ase.AseSystem.cell",
    "فيتوميك_سيستيمس_اس_اس_سيستيم_كان_وراب": "featomic.systems.ase.AseSystem.can_wrap",
    "فيتوميك_سيستيمس_اس_اس_سيستيم_كومبوت_نيغبورس": "featomic.systems.ase.AseSystem.compute_neighbors",
    "فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم": "featomic.systems.pyscf.PyscfSystem",
    "فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_أزواج": "featomic.systems.pyscf.PyscfSystem.pairs",
    "فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_أزواج_كونتينينج": "featomic.systems.pyscf.PyscfSystem.pairs_containing",
    "فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_أنواع": "featomic.systems.pyscf.PyscfSystem.types",
    "فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_بوسيتيونس": "featomic.systems.pyscf.PyscfSystem.positions",
    "فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_حجم": "featomic.systems.pyscf.PyscfSystem.size",
    "فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_سيل": "featomic.systems.pyscf.PyscfSystem.cell",
    "فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_كان_وراب": "featomic.systems.pyscf.PyscfSystem.can_wrap",
    "فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_كومبوت_نيغبورس": "featomic.systems.pyscf.PyscfSystem.compute_neighbors",
    "فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم": "featomic.systems.chemfiles.ChemfilesSystem",
    "فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_أزواج": "featomic.systems.chemfiles.ChemfilesSystem.pairs",
    "فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_أزواج_كونتينينج": "featomic.systems.chemfiles.ChemfilesSystem.pairs_containing",
    "فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_أنواع": "featomic.systems.chemfiles.ChemfilesSystem.types",
    "فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_بوسيتيونس": "featomic.systems.chemfiles.ChemfilesSystem.positions",
    "فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_حجم": "featomic.systems.chemfiles.ChemfilesSystem.size",
    "فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_سيل": "featomic.systems.chemfiles.ChemfilesSystem.cell",
    "فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_كان_وراب": "featomic.systems.chemfiles.ChemfilesSystem.can_wrap",
    "فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_كومبوت_نيغبورس": "featomic.systems.chemfiles.ChemfilesSystem.compute_neighbors",
    "فيتوميك_سيستيمس_تشيمفيليس_جلب_نوع_فور_نون_يليمينت": "featomic.systems.chemfiles.get_type_for_non_element",
    "فيتوميك_سيستيمس_وراب_سيستيم": "featomic.systems.wrap_system",
    "فيتوميك_سيستيمس_ينتو_سيستيم": "featomic.systems.IntoSystem",
    "فيتوميك_كالكولاتور_أساس_كالكولاتور_أساس": "featomic.calculator_base.CalculatorBase",
    "فيتوميك_كالكولاتور_أساس_كالكولاتور_أساس_كومبوت": "featomic.calculator_base.CalculatorBase.compute",
    "فيتوميك_كالكولاتورس_اتوميك_كومبوسيتيون": "featomic.calculators.AtomicComposition",
    "فيتوميك_كالكولاتورس_دومي_كالكولاتور": "featomic.calculators.DummyCalculator",
    "فيتوميك_كالكولاتورس_سفيريكال_يكسبانسيون": "featomic.calculators.SphericalExpansion",
    "فيتوميك_كالكولاتورس_سفيريكال_يكسبانسيون_حسب_زوج": "featomic.calculators.SphericalExpansionByPair",
    "فيتوميك_كالكولاتورس_سوب_بوير_سبيكتروم": "featomic.calculators.SoapPowerSpectrum",
    "فيتوميك_كالكولاتورس_سوب_راديال_سبيكتروم": "featomic.calculators.SoapRadialSpectrum",
    "فيتوميك_كالكولاتورس_لود_سفيريكال_يكسبانسيون": "featomic.calculators.LodeSphericalExpansion",
    "فيتوميك_كالكولاتورس_مرتب_ديستانسيس": "featomic.calculators.SortedDistances",
    "فيتوميك_كالكولاتورس_نيغبور_قائمة": "featomic.calculators.NeighborList",
    "فيتوميك_كوتوف_ستيب": "featomic.cutoff.Step",
    "فيتوميك_كوتوف_ستيب_جلب_هيبيرس": "featomic.cutoff.Step.get_hypers",
    "فيتوميك_كوتوف_ستيب_كومبوت": "featomic.cutoff.Step.compute",
    "فيتوميك_كوتوف_سموثينج_فونكتيون": "featomic.cutoff.SmoothingFunction",
    "فيتوميك_كوتوف_سموثينج_فونكتيون_جلب_هيبيرس": "featomic.cutoff.SmoothingFunction.get_hypers",
    "فيتوميك_كوتوف_سموثينج_فونكتيون_كومبوت": "featomic.cutoff.SmoothingFunction.compute",
    "فيتوميك_كوتوف_شيفتيد_كوسين": "featomic.cutoff.ShiftedCosine",
    "فيتوميك_كوتوف_شيفتيد_كوسين_جلب_هيبيرس": "featomic.cutoff.ShiftedCosine.get_hypers",
    "فيتوميك_كوتوف_شيفتيد_كوسين_كومبوت": "featomic.cutoff.ShiftedCosine.compute",
    "فيتوميك_كوتوف_كوتوف": "featomic.cutoff.Cutoff",
}

FEATOMIC_CONSTS = {
    "فيتوميك_باسيس_HAS_SCIPY": "featomic.basis.HAS_SCIPY",
    "فيتوميك_دينسيتي_HAS_SCIPY": "featomic.density.HAS_SCIPY",
    "فيتوميك_سبلينيس_HAS_SCIPY": "featomic.splines.HAS_SCIPY",
    "فيتوميك_ستاتوس_فيتوميك_سوكسيس": "featomic.status.FEATOMIC_SUCCESS",
    "فيتوميك_سجل_فيتوميك_LOG_LEVEL_DEBUG": "featomic.log.FEATOMIC_LOG_LEVEL_DEBUG",
    "فيتوميك_سجل_فيتوميك_LOG_LEVEL_ERROR": "featomic.log.FEATOMIC_LOG_LEVEL_ERROR",
    "فيتوميك_سجل_فيتوميك_LOG_LEVEL_INFO": "featomic.log.FEATOMIC_LOG_LEVEL_INFO",
    "فيتوميك_سجل_فيتوميك_LOG_LEVEL_TRACE": "featomic.log.FEATOMIC_LOG_LEVEL_TRACE",
    "فيتوميك_سجل_فيتوميك_LOG_LEVEL_WARN": "featomic.log.FEATOMIC_LOG_LEVEL_WARN",
    "فيتوميك_سيستيمس_HAVE_ASE": "featomic.systems.HAVE_ASE",
    "فيتوميك_سيستيمس_HAVE_PYSCF": "featomic.systems.HAVE_PYSCF",
    "فيتوميك_سيستيمس_HAVE_تشيمفيليس": "featomic.systems.HAVE_CHEMFILES",
    "فيتوميك_سيستيمس_اس_HAVE_ASE": "featomic.systems.ase.HAVE_ASE",
    "فيتوميك_سيستيمس_بيسكف_HAVE_PYSCF": "featomic.systems.pyscf.HAVE_PYSCF",
    "فيتوميك_سيستيمس_تشيمفيليس_HAVE_تشيمفيليس": "featomic.systems.chemfiles.HAVE_CHEMFILES",
    "فيتوميك_كالكولاتور_أساس_فيتوميك_بوفير_SIZE_ERROR": "featomic.calculator_base.FEATOMIC_BUFFER_SIZE_ERROR",
}

IMPORT_MODULES = ['featomic', 'featomic.basis', 'featomic.calculator_base', 'featomic.calculators', 'featomic.cutoff', 'featomic.density', 'featomic.log', 'featomic.profiling', 'featomic.splines', 'featomic.status', 'featomic.systems', 'featomic.systems.ase', 'featomic.systems.base', 'featomic.systems.chemfiles', 'featomic.systems.pyscf']
IMPORT_CHECK = r"(?<![\w.])(?:featomic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FEATOMIC_HELP = [
    "# featomic - مكتبة featomic للغة APL",
]

_FEATOMIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _featomic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FEATOMIC_CONSTS:
        return FEATOMIC_CONSTS[word]
    if word in FEATOMIC_FUNCS:
        return FEATOMIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FEATOMIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FEATOMIC_TOKEN.sub(_featomic_replace, text)
