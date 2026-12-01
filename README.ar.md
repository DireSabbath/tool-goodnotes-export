> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# goodnotes-export

يصدّر ملف `.goodnotes` من GoodNotes 5/6 في مرة واحدة إلى ثلاثة أشياء:

1. **ملف PDF للملاحظات مع الكتابة اليدوية** (الحبر والقلم الفسفوري والخطوط المتجهة)
2. **ملفات PDF للمواد الأصلية التي تم استيرادها** (عناصر `%PDF` داخل `attachments/` في الأرشيف)
3. **تسجيل المحاضرة** (`.m4a` وما شابه؛ يُحدَّد الامتداد من ترويسة الملف)

لا تُرفع أي مواد دراسية فعلية إلى المستودع. هذه سلسلة أدوات تحويل، وليست مكتبة لمحتوى الملاحظات.

## التقنيات

| الطبقة | الاختيار |
| --- | --- |
| اللغة | Python 3.11+ |
| التحليل | [Kaih1825/parser-for-goodnotes](https://github.com/Kaih1825/parser-for-goodnotes) (pip: `goodnotes-document-parser` / `goodnotes_re`) |
| ملف الملاحظات PDF | يحوّل المحلل الصفحات إلى SVG ثم يركّب CairoSVG ملف PDF متعدد الصفحات |
| المواد الأصلية | تُستخرج عناصر `%PDF-` من ملف zip ثم يزيل PyMuPDF الصفحات الفارغة بصرياً من البداية والنهاية (`--keep-blank-pages` يبقيها) |
| الصوت | `GoodNotesDocument.export_audio`، والحاوية غالباً MPEG-4 (`ftyp`) |

ملف `.goodnotes` نفسه ملف zip: يحتوي `notes/` على بيانات الصفحات بصيغة protobuf، ويحتوي `attachments/` على ملفات PDF والصوت. تحتوي المواد الأصلية في المرفقات أحياناً على صفحات فارغة بمقاس Letter قبل الشرائح الحقيقية وبعدها، وتُقتطع افتراضياً فلا تبقى إلا الصفحات ذات المحتوى.

## التثبيت

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

على Windows يحتاج CairoSVG إلى Cairo مثبّت على الجهاز. إذا أبلغ `gn-export-pdf` أو هذا السكربت عن مكتبة DLL مفقودة أثناء تركيب ملف PDF، فثبّت بيئة تشغيل GTK3 (وتشمل cairo) ثم أعد فتح الطرفية.

## الاستخدام

```powershell
python export_goodnotes.py "笔记.goodnotes"
python export_goodnotes.py "笔记.goodnotes" -o .\out
python export_goodnotes.py "笔记.goodnotes" --keep-blank-pages
```

يُكتب الناتج افتراضياً بجوار ملف الإدخال:

- `{اسم الملف}.pdf` — مع الكتابة اليدوية
- `{اسم الملف}-original.pdf` — المواد الأصلية (مع `-2` و`-3` عند تعددها؛ وقد أُزيلت الصفحات الفارغة من البداية والنهاية افتراضياً)
- `{اسم الملف}-audio.m4a` — الصوت (مع `-2` عند تعدد المقاطع)

يمكن أيضاً استخدام واجهة سطر الأوامر الخاصة بالمشروع الأصلي مباشرة:

```powershell
gn-inspect notebook.goodnotes
gn-export-pdf -a -o notes.pdf notebook.goodnotes
```

## مثال تم التحقق منه على هذا الجهاز

`3公司财务整体逻辑.goodnotes`: ملف PDF من 13 صفحة مع الكتابة اليدوية + 13 صفحة من المواد الأصلية (كان المرفق 77 صفحة، وتم اقتطاع صفحات Letter الفارغة من البداية والنهاية) + نحو 4 دقائق و55 ثانية من الصوت. الملف المصدر غير مرفوع إلى المستودع.
