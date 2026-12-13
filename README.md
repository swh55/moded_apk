# APKs عربية معدّلة — Arabic Universal Builds

مستودع شخصي لنسخ APK معدّلة تعمل باللغة العربية دائماً بغض النظر عن لغة نظام أندرويد.

## 1) Energy-Mate 2.9.9.0 — نسخة عربية كاملة (v2)

**EnergyMate_2.9.9.0_Arabic_Universal.apk**

نسخة معدّلة من تطبيق Energy-Mate (com.eybond.smartclient.energymate، إصدار 2.9.9.0 / versionCode 78) تعرض الواجهة بالعربية بالكامل **مهما كانت لغة نظام أندرويد** — دُمجت الترجمة في القيم الافتراضية للموارد وحُذفت كل ملفات اللغات الأخرى.

### التحميل
- `https://github.com/swh55/moded_apk/releases/download/EnergyMate-v2.9.9.0-Arabic/EnergyMate_2.9.9.0_Arabic_Universal.apk`

### مواصفات الملف
- الإصدار: 2.9.9.0 (versionCode 78)، minSdk 24 / targetSdk 36
- الحجم: ~110 MB
- موقّع بتوقيع v1 + v2 + v3 مع محاذاة zipalign

### نطاق التعريب
- كل نصوص الواجهة (1900+ سلسلة نصية) بما فيها القوائم المنسدلة والمصفوفات والجمل المركّبة
- عناوين معلمات الأجهزة في وضع المراقبة المحلية (ملفات البروتوكول JSON: العاكس، البطارية، الشبكة، الأطوار…)
- نصوص الواجهات المضمّنة في Layouts
- أُبقي بالإنجليزية فقط: أسماء العلامات (Wi-Fi, WeChat, BMS…) والاختصارات التقنية ورموز الجودة والمقاييس

### تحديث v2 — مراجعة شاملة وترجمة كاملة
- تُرجمت كل النصوص الصينية المتبقية من المكتبات المضمّنة (EasyPhotos، BRVAH، PickerView، QMUI، Umeng، XPopup، SmartRefreshLayout…): أزرار الكاميرا والألبوم والإلغاء والتحديث والتنزيل…
- تُرجمت النصوص الثابتة داخل ملفات Layout: التقاط صورة، الألبوم، مشاركة، رجوع، تدوير، اقتصاص، إعدادات المطور، إلخ.
- أُزيلت لغة الفيتنامية المتبقية (values-vi) — العربية هي اللغة الوحيدة في الحزمة الآن (تحقق aapt: locales افتراضية فقط).
- **هذه النسخة v2 موقّعة بمفتاح جديد**: أزل النسخة السابقة قبل تثبيتها.

## 2) Epson Smart Panel 5.5.0 — نسخة عربية كاملة (v2)

**EpsonSmartPanel_5.5.0_Arabic_Universal.apk**

نسخة معدلة من تطبيق Epson Smart Panel (5.5.0 / versionCode 5050012) تعرض واجهته بالعربية دائماً.

### التحميل
- `https://github.com/swh55/moded_apk/releases/download/v5.5.0-arabic/EpsonSmartPanel_5.5.0_Arabic_Universal.apk`
- `https://github.com/swh55/moded_apk/releases/download/v5.5.0-arabic-universal/EpsonSmartPanel_5.5.0_Arabic_Universal.apk`

### مواصفات الملف
- التطبيق: Epson Smart Panel (com.epson.epsonsmart) — Seiko Epson Corporation
- الإصدار: 5.5.0 (versionCode 5050012)، Android 9.0+ (minSdk 28 / targetSdk 36)
- المعالجات: arm64-v8a و armeabi-v7a (Universal)
- الحجم: ~119 MB
- موقّع بتوقيع v2 + v3 مع محاذاة zipalign

## طريقة التثبيت
1. إذا كانت لديك نسخة معدّلة سابقة من التطبيق نفسه: بالنسبة لـ Epson يمكن التحديث فوقها (نفس المفتاح)، أما Energy-Mate v2 فيجب إزالة النسخة السابقة أولاً (مفتاح توقيع جديد).
2. إذا كان التطبيق الأصلي من المتجر مثبتاً: أزل تثبيته أولاً (التوقيع مختلف).
3. فعّل التثبيت من مصادر غير معروفة ثم افتح ملف APK.

> مستودع لأغراض الأرشفة الشخصية. التطبيقات الأصلية ملك لأصحابها (Eybond / Seiko Epson).
