# مكتبة featomic للغة APL

مكتبة featomic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `featomic`.

## التثبيت

```
عمار مكتبة تحميل featomic
```

أو من داخل مشروعك:

```apl
استورد featomic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `featomic`، فلازم تكون متسطبة:

```
pip install featomic
```

## الكلمات اللي بتضيفها

**141 عنصراً عربياً** (الدوال: 125، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيتوميك_باسيس_تينسور_ضرب` | `featomic.basis.TensorProduct` | دالة |
| `فيتوميك_باسيس_تينسور_ضرب_انجولار_تشانيلس` | `featomic.basis.TensorProduct.angular_channels` | دالة |
| `فيتوميك_باسيس_تينسور_ضرب_جلب_هيبيرس` | `featomic.basis.TensorProduct.get_hypers` | دالة |
| `فيتوميك_باسيس_تينسور_ضرب_راديال_باسيس` | `featomic.basis.TensorProduct.radial_basis` | دالة |
| `فيتوميك_باسيس_جتو` | `featomic.basis.Gto` | دالة |
| `فيتوميك_باسيس_جتو_جلب_هيبيرس` | `featomic.basis.Gto.get_hypers` | دالة |
| `فيتوميك_باسيس_جتو_كومبوت_بريميتيف` | `featomic.basis.Gto.compute_primitive` | دالة |
| `فيتوميك_باسيس_راديال_باسيس` | `featomic.basis.RadialBasis` | دالة |
| `فيتوميك_باسيس_راديال_باسيس_جلب_هيبيرس` | `featomic.basis.RadialBasis.get_hypers` | دالة |
| `فيتوميك_باسيس_راديال_باسيس_فينيت_ديفيرينسيس_ديريفاتيف` | `featomic.basis.RadialBasis.finite_differences_derivative` | دالة |
| `فيتوميك_باسيس_راديال_باسيس_كومبوت` | `featomic.basis.RadialBasis.compute` | دالة |
| `فيتوميك_باسيس_راديال_باسيس_كومبوت_بريميتيف` | `featomic.basis.RadialBasis.compute_primitive` | دالة |
| `فيتوميك_باسيس_سفيريكال_بيسيل` | `featomic.basis.SphericalBessel` | دالة |
| `فيتوميك_باسيس_سفيريكال_بيسيل_كومبوت_بريميتيف` | `featomic.basis.SphericalBessel.compute_primitive` | دالة |
| `فيتوميك_باسيس_لابلاسيان_يجينستات` | `featomic.basis.LaplacianEigenstate` | دالة |
| `فيتوميك_باسيس_لابلاسيان_يجينستات_انجولار_تشانيلس` | `featomic.basis.LaplacianEigenstate.angular_channels` | دالة |
| `فيتوميك_باسيس_لابلاسيان_يجينستات_جلب_هيبيرس` | `featomic.basis.LaplacianEigenstate.get_hypers` | دالة |
| `فيتوميك_باسيس_لابلاسيان_يجينستات_راديال_باسيس` | `featomic.basis.LaplacianEigenstate.radial_basis` | دالة |
| `فيتوميك_باسيس_مونوميالس` | `featomic.basis.Monomials` | دالة |
| `فيتوميك_باسيس_مونوميالس_كومبوت_بريميتيف` | `featomic.basis.Monomials.compute_primitive` | دالة |
| `فيتوميك_باسيس_يكسبانسيون_باسيس` | `featomic.basis.ExpansionBasis` | دالة |
| `فيتوميك_باسيس_يكسبانسيون_باسيس_انجولار_تشانيلس` | `featomic.basis.ExpansionBasis.angular_channels` | دالة |
| `فيتوميك_باسيس_يكسبانسيون_باسيس_جلب_هيبيرس` | `featomic.basis.ExpansionBasis.get_hypers` | دالة |
| `فيتوميك_باسيس_يكسبانسيون_باسيس_راديال_باسيس` | `featomic.basis.ExpansionBasis.radial_basis` | دالة |
| `فيتوميك_باسيس_يكسبليسيت` | `featomic.basis.Explicit` | دالة |
| `فيتوميك_باسيس_يكسبليسيت_انجولار_تشانيلس` | `featomic.basis.Explicit.angular_channels` | دالة |
| `فيتوميك_باسيس_يكسبليسيت_جلب_هيبيرس` | `featomic.basis.Explicit.get_hypers` | دالة |
| `فيتوميك_باسيس_يكسبليسيت_راديال_باسيس` | `featomic.basis.Explicit.radial_basis` | دالة |
| `فيتوميك_بروفيلينج_بروفيلير` | `featomic.profiling.Profiler` | دالة |
| `فيتوميك_بروفيلينج_بروفيلير_اس_تابل` | `featomic.profiling.Profiler.as_table` | دالة |
| `فيتوميك_بروفيلينج_بروفيلير_اس_جسون` | `featomic.profiling.Profiler.as_json` | دالة |
| `فيتوميك_بروفيلينج_بروفيلير_اس_شورت_تابل` | `featomic.profiling.Profiler.as_short_table` | دالة |
| `فيتوميك_دينسيتي_اتوميك_دينسيتي` | `featomic.density.AtomicDensity` | دالة |
| `فيتوميك_دينسيتي_اتوميك_دينسيتي_جلب_هيبيرس` | `featomic.density.AtomicDensity.get_hypers` | دالة |
| `فيتوميك_دينسيتي_اتوميك_دينسيتي_كومبوت` | `featomic.density.AtomicDensity.compute` | دالة |
| `فيتوميك_دينسيتي_جاوسيان` | `featomic.density.Gaussian` | دالة |
| `فيتوميك_دينسيتي_جاوسيان_جلب_هيبيرس` | `featomic.density.Gaussian.get_hypers` | دالة |
| `فيتوميك_دينسيتي_جاوسيان_كومبوت` | `featomic.density.Gaussian.compute` | دالة |
| `فيتوميك_دينسيتي_ديراك_فرق` | `featomic.density.DiracDelta` | دالة |
| `فيتوميك_دينسيتي_ديراك_فرق_جلب_هيبيرس` | `featomic.density.DiracDelta.get_hypers` | دالة |
| `فيتوميك_دينسيتي_ديراك_فرق_كومبوت` | `featomic.density.DiracDelta.compute` | دالة |
| `فيتوميك_دينسيتي_راديال_سكالينج` | `featomic.density.RadialScaling` | دالة |
| `فيتوميك_دينسيتي_راديال_سكالينج_جلب_هيبيرس` | `featomic.density.RadialScaling.get_hypers` | دالة |
| `فيتوميك_دينسيتي_راديال_سكالينج_كومبوت` | `featomic.density.RadialScaling.compute` | دالة |
| `فيتوميك_دينسيتي_سميريد_بوير_لاو` | `featomic.density.SmearedPowerLaw` | دالة |
| `فيتوميك_دينسيتي_سميريد_بوير_لاو_جلب_هيبيرس` | `featomic.density.SmearedPowerLaw.get_hypers` | دالة |
| `فيتوميك_دينسيتي_سميريد_بوير_لاو_كومبوت` | `featomic.density.SmearedPowerLaw.compute` | دالة |
| `فيتوميك_دينسيتي_ويلات_2018` | `featomic.density.Willatt2018` | دالة |
| `فيتوميك_دينسيتي_ويلات_2018_جلب_هيبيرس` | `featomic.density.Willatt2018.get_hypers` | دالة |
| `فيتوميك_دينسيتي_ويلات_2018_كومبوت` | `featomic.density.Willatt2018.compute` | دالة |
| `فيتوميك_سبلينيس_سبلين` | `featomic.splines.Spline` | دالة |
| `فيتوميك_سبلينيس_سبلين_أضف_بوينتس` | `featomic.splines.Spline.add_points` | دالة |
| `فيتوميك_سبلينيس_سبلين_كومبوت` | `featomic.splines.Spline.compute` | دالة |
| `فيتوميك_سبلينيس_سبلين_ويث_اكوراسي` | `featomic.splines.Spline.with_accuracy` | دالة |
| `فيتوميك_سبلينيس_سبلينيد_راديال_باسيس` | `featomic.splines.SplinedRadialBasis` | دالة |
| `فيتوميك_سبلينيس_سبلينيد_راديال_باسيس_جلب_هيبيرس` | `featomic.splines.SplinedRadialBasis.get_hypers` | دالة |
| `فيتوميك_سبلينيس_سبلينيد_راديال_باسيس_كومبوت_بريميتيف` | `featomic.splines.SplinedRadialBasis.compute_primitive` | دالة |
| `فيتوميك_سبلينيس_سوب_سبلينير` | `featomic.splines.SoapSpliner` | دالة |
| `فيتوميك_سبلينيس_سوب_سبلينير_جلب_هيبيرس` | `featomic.splines.SoapSpliner.get_hypers` | دالة |
| `فيتوميك_سبلينيس_لود_سبلينير` | `featomic.splines.LodeSpliner` | دالة |
| `فيتوميك_سبلينيس_لود_سبلينير_جلب_هيبيرس` | `featomic.splines.LodeSpliner.get_hypers` | دالة |
| `فيتوميك_ستاتوس_آخر_خطأ` | `featomic.status.last_error` | دالة |
| `فيتوميك_ستاتوس_فيتوميك_خطأ` | `featomic.status.FeatomicError` | دالة |
| `فيتوميك_سجل_افتراضي_تسجيل_رد_نداء` | `featomic.log.default_logging_callback` | دالة |
| `فيتوميك_سجل_ضبط_تسجيل_رد_نداء` | `featomic.log.set_logging_callback` | دالة |
| `فيتوميك_سيستيمس_أساس_سيستيم_أساس` | `featomic.systems.base.SystemBase` | دالة |
| `فيتوميك_سيستيمس_أساس_سيستيم_أساس_أزواج` | `featomic.systems.base.SystemBase.pairs` | دالة |
| `فيتوميك_سيستيمس_أساس_سيستيم_أساس_أزواج_كونتينينج` | `featomic.systems.base.SystemBase.pairs_containing` | دالة |
| `فيتوميك_سيستيمس_أساس_سيستيم_أساس_أنواع` | `featomic.systems.base.SystemBase.types` | دالة |
| `فيتوميك_سيستيمس_أساس_سيستيم_أساس_بوسيتيونس` | `featomic.systems.base.SystemBase.positions` | دالة |
| `فيتوميك_سيستيمس_أساس_سيستيم_أساس_حجم` | `featomic.systems.base.SystemBase.size` | دالة |
| `فيتوميك_سيستيمس_أساس_سيستيم_أساس_سيل` | `featomic.systems.base.SystemBase.cell` | دالة |
| `فيتوميك_سيستيمس_أساس_سيستيم_أساس_كومبوت_نيغبورس` | `featomic.systems.base.SystemBase.compute_neighbors` | دالة |
| `فيتوميك_سيستيمس_أساس_كاتش_يكسيبتيونس` | `featomic.systems.base.catch_exceptions` | دالة |
| `فيتوميك_سيستيمس_اس_اس_سيستيم` | `featomic.systems.ase.AseSystem` | دالة |
| `فيتوميك_سيستيمس_اس_اس_سيستيم_أزواج` | `featomic.systems.ase.AseSystem.pairs` | دالة |
| `فيتوميك_سيستيمس_اس_اس_سيستيم_أزواج_كونتينينج` | `featomic.systems.ase.AseSystem.pairs_containing` | دالة |
| `فيتوميك_سيستيمس_اس_اس_سيستيم_أنواع` | `featomic.systems.ase.AseSystem.types` | دالة |
| `فيتوميك_سيستيمس_اس_اس_سيستيم_بوسيتيونس` | `featomic.systems.ase.AseSystem.positions` | دالة |
| `فيتوميك_سيستيمس_اس_اس_سيستيم_حجم` | `featomic.systems.ase.AseSystem.size` | دالة |
| `فيتوميك_سيستيمس_اس_اس_سيستيم_سيل` | `featomic.systems.ase.AseSystem.cell` | دالة |
| `فيتوميك_سيستيمس_اس_اس_سيستيم_كان_وراب` | `featomic.systems.ase.AseSystem.can_wrap` | دالة |
| `فيتوميك_سيستيمس_اس_اس_سيستيم_كومبوت_نيغبورس` | `featomic.systems.ase.AseSystem.compute_neighbors` | دالة |
| `فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم` | `featomic.systems.pyscf.PyscfSystem` | دالة |
| `فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_أزواج` | `featomic.systems.pyscf.PyscfSystem.pairs` | دالة |
| `فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_أزواج_كونتينينج` | `featomic.systems.pyscf.PyscfSystem.pairs_containing` | دالة |
| `فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_أنواع` | `featomic.systems.pyscf.PyscfSystem.types` | دالة |
| `فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_بوسيتيونس` | `featomic.systems.pyscf.PyscfSystem.positions` | دالة |
| `فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_حجم` | `featomic.systems.pyscf.PyscfSystem.size` | دالة |
| `فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_سيل` | `featomic.systems.pyscf.PyscfSystem.cell` | دالة |
| `فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_كان_وراب` | `featomic.systems.pyscf.PyscfSystem.can_wrap` | دالة |
| `فيتوميك_سيستيمس_بيسكف_بيسكف_سيستيم_كومبوت_نيغبورس` | `featomic.systems.pyscf.PyscfSystem.compute_neighbors` | دالة |
| `فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم` | `featomic.systems.chemfiles.ChemfilesSystem` | دالة |
| `فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_أزواج` | `featomic.systems.chemfiles.ChemfilesSystem.pairs` | دالة |
| `فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_أزواج_كونتينينج` | `featomic.systems.chemfiles.ChemfilesSystem.pairs_containing` | دالة |
| `فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_أنواع` | `featomic.systems.chemfiles.ChemfilesSystem.types` | دالة |
| `فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_بوسيتيونس` | `featomic.systems.chemfiles.ChemfilesSystem.positions` | دالة |
| `فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_حجم` | `featomic.systems.chemfiles.ChemfilesSystem.size` | دالة |
| `فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_سيل` | `featomic.systems.chemfiles.ChemfilesSystem.cell` | دالة |
| `فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_كان_وراب` | `featomic.systems.chemfiles.ChemfilesSystem.can_wrap` | دالة |
| `فيتوميك_سيستيمس_تشيمفيليس_تشيمفيليس_سيستيم_كومبوت_نيغبورس` | `featomic.systems.chemfiles.ChemfilesSystem.compute_neighbors` | دالة |
| `فيتوميك_سيستيمس_تشيمفيليس_جلب_نوع_فور_نون_يليمينت` | `featomic.systems.chemfiles.get_type_for_non_element` | دالة |
| `فيتوميك_سيستيمس_وراب_سيستيم` | `featomic.systems.wrap_system` | دالة |
| `فيتوميك_سيستيمس_ينتو_سيستيم` | `featomic.systems.IntoSystem` | دالة |
| `فيتوميك_كالكولاتور_أساس_كالكولاتور_أساس` | `featomic.calculator_base.CalculatorBase` | دالة |
| `فيتوميك_كالكولاتور_أساس_كالكولاتور_أساس_كومبوت` | `featomic.calculator_base.CalculatorBase.compute` | دالة |
| `فيتوميك_كالكولاتورس_اتوميك_كومبوسيتيون` | `featomic.calculators.AtomicComposition` | دالة |
| `فيتوميك_كالكولاتورس_دومي_كالكولاتور` | `featomic.calculators.DummyCalculator` | دالة |
| `فيتوميك_كالكولاتورس_سفيريكال_يكسبانسيون` | `featomic.calculators.SphericalExpansion` | دالة |
| `فيتوميك_كالكولاتورس_سفيريكال_يكسبانسيون_حسب_زوج` | `featomic.calculators.SphericalExpansionByPair` | دالة |
| `فيتوميك_كالكولاتورس_سوب_بوير_سبيكتروم` | `featomic.calculators.SoapPowerSpectrum` | دالة |
| `فيتوميك_كالكولاتورس_سوب_راديال_سبيكتروم` | `featomic.calculators.SoapRadialSpectrum` | دالة |
| `فيتوميك_كالكولاتورس_لود_سفيريكال_يكسبانسيون` | `featomic.calculators.LodeSphericalExpansion` | دالة |
| `فيتوميك_كالكولاتورس_مرتب_ديستانسيس` | `featomic.calculators.SortedDistances` | دالة |
| `فيتوميك_كالكولاتورس_نيغبور_قائمة` | `featomic.calculators.NeighborList` | دالة |
| `فيتوميك_كوتوف_ستيب` | `featomic.cutoff.Step` | دالة |
| `فيتوميك_كوتوف_ستيب_جلب_هيبيرس` | `featomic.cutoff.Step.get_hypers` | دالة |
| `فيتوميك_كوتوف_ستيب_كومبوت` | `featomic.cutoff.Step.compute` | دالة |
| `فيتوميك_كوتوف_سموثينج_فونكتيون` | `featomic.cutoff.SmoothingFunction` | دالة |
| `فيتوميك_كوتوف_سموثينج_فونكتيون_جلب_هيبيرس` | `featomic.cutoff.SmoothingFunction.get_hypers` | دالة |
| `فيتوميك_كوتوف_سموثينج_فونكتيون_كومبوت` | `featomic.cutoff.SmoothingFunction.compute` | دالة |
| `فيتوميك_كوتوف_شيفتيد_كوسين` | `featomic.cutoff.ShiftedCosine` | دالة |
| `فيتوميك_كوتوف_شيفتيد_كوسين_جلب_هيبيرس` | `featomic.cutoff.ShiftedCosine.get_hypers` | دالة |
| `فيتوميك_كوتوف_شيفتيد_كوسين_كومبوت` | `featomic.cutoff.ShiftedCosine.compute` | دالة |
| `فيتوميك_كوتوف_كوتوف` | `featomic.cutoff.Cutoff` | دالة |
| `فيتوميك_باسيس_HAS_SCIPY` | `featomic.basis.HAS_SCIPY` | ثابت |
| `فيتوميك_دينسيتي_HAS_SCIPY` | `featomic.density.HAS_SCIPY` | ثابت |
| `فيتوميك_سبلينيس_HAS_SCIPY` | `featomic.splines.HAS_SCIPY` | ثابت |
| `فيتوميك_ستاتوس_فيتوميك_سوكسيس` | `featomic.status.FEATOMIC_SUCCESS` | ثابت |
| `فيتوميك_سجل_فيتوميك_LOG_LEVEL_DEBUG` | `featomic.log.FEATOMIC_LOG_LEVEL_DEBUG` | ثابت |
| `فيتوميك_سجل_فيتوميك_LOG_LEVEL_ERROR` | `featomic.log.FEATOMIC_LOG_LEVEL_ERROR` | ثابت |
| `فيتوميك_سجل_فيتوميك_LOG_LEVEL_INFO` | `featomic.log.FEATOMIC_LOG_LEVEL_INFO` | ثابت |
| `فيتوميك_سجل_فيتوميك_LOG_LEVEL_TRACE` | `featomic.log.FEATOMIC_LOG_LEVEL_TRACE` | ثابت |
| `فيتوميك_سجل_فيتوميك_LOG_LEVEL_WARN` | `featomic.log.FEATOMIC_LOG_LEVEL_WARN` | ثابت |
| `فيتوميك_سيستيمس_HAVE_ASE` | `featomic.systems.HAVE_ASE` | ثابت |
| `فيتوميك_سيستيمس_HAVE_PYSCF` | `featomic.systems.HAVE_PYSCF` | ثابت |
| `فيتوميك_سيستيمس_HAVE_تشيمفيليس` | `featomic.systems.HAVE_CHEMFILES` | ثابت |
| `فيتوميك_سيستيمس_اس_HAVE_ASE` | `featomic.systems.ase.HAVE_ASE` | ثابت |
| `فيتوميك_سيستيمس_بيسكف_HAVE_PYSCF` | `featomic.systems.pyscf.HAVE_PYSCF` | ثابت |
| `فيتوميك_سيستيمس_تشيمفيليس_HAVE_تشيمفيليس` | `featomic.systems.chemfiles.HAVE_CHEMFILES` | ثابت |
| `فيتوميك_كالكولاتور_أساس_فيتوميك_بوفير_SIZE_ERROR` | `featomic.calculator_base.FEATOMIC_BUFFER_SIZE_ERROR` | ثابت |
