# AI Agents من الصفر للاحتراف · تلخيص مفصّل للسلسلة كاملة

تلخيص عربي مفصّل لسلسلة **«AI Agents من الصفر للاحتراف»** من قناة [Sarah Ghanem – AI & Automation (بالعربي)](https://youtube.com/playlist?list=PL9Qegr_MRNAE8b0L2yG7wG0cPB3FyDrUo).

- **18 فيديو** · المدة الكلية حوالي **ساعتين و37 دقيقة**
- مسارين: **Python + OpenAI Agents SDK** (فيديوهات 1 إلى 10)، و**n8n** (فيديوهات 11 إلى 17)، وفيديو مصطلحات (18)
- التلخيص مبني على **محتوى الفيديوهات نفسها** (الصوت والوصف والكود المنشور)، مش على العناوين

## المخرجات

| المخرج | الملف | اللينك |
|---|---|---|
| الموقع (نسخة مقروءة على النت) | `index.html` | https://sara-assistant-eg.github.io/ai-agents-playlist-summary/ |
| التلخيص الكامل (Markdown) | [`summary.md`](summary.md) | في الريبو |
| PDF (22 صفحة، A4، عربي RTL) | [`ai-agents-playlist-summary.pdf`](ai-agents-playlist-summary.pdf) | في الريبو |

## إيه اللي جوه التلخيص

- **الجزء الأول:** أساسيات الـ Agent، والـ**7 مكونات** اللي لازم تصممها قبل أي سطر كود.
- **الجزء التاني:** بناء Agent كامل بالكود (سيت أب، مفتاح API، أول Agent، Tools، Multi-agent، Guardrails، Memory) مع مراجعة البلوكات السبعة على المشروع في كل فيديو.
- **الجزء التالت:** نفس المبادئ على n8n في مشروع **AI Sales Agent** بيبعت عروض سعر فعلاً (Instructions، Knowledge Base، Tools، اختبار، Guardrails، Recovery).
- **الجزء الرابع:** مصطلحات (AI / Gen AI / Agentic / RAG / LLM) وأفكار مشاريع.
- **ملاحق:** Checklist للـ7 مكونات · قاموس مصطلحات · الفجوات اللي السلسلة مش بتغطيها · الروابط · خطة تنفيذ في 7 أيام · 5 أسئلة اختبار.

## هيكل الريبو

```
summary.md                        التلخيص الكامل (المصدر)
index.html                        الموقع (صفحة واحدة، RTL، وضع ليلي/نهاري)
ai-agents-playlist-summary.pdf    نسخة PDF جاهزة للقراءة أو الطباعة
build.py                          بيبني index.html و print.html من summary.md
print.html                        نسخة مخصصة للطباعة (بتتولد أوتوماتيك)
```

لو عدّلت في `summary.md`:

```bash
python3 build.py
google-chrome --headless --no-pdf-header-footer --print-to-pdf=ai-agents-playlist-summary.pdf print.html
```

## ملاحظات

- أسماء الموديلات وواجهة n8n وأسعار الـ APIs بتتغير بسرعة. أي رقم أو اسم أداة في التلخيص اتأكد منه من التوثيق الرسمي وقت التنفيذ.
- الكود الأصلي للسلسلة على GitHub: [مسار Python](https://github.com/SarahGhanem/AI-Agents-with-Open-AI-SDK-and-Python) و[مسار n8n](https://github.com/SarahGhanem/AI-Sales-Agent).
- التلخيص ده مادة تعليمية مستقلة، مش تابع للقناة.

## المصدر

Sarah Ghanem (AI & Automation بالعربي): [AI Agents من الصفر للاحتراف](https://youtube.com/playlist?list=PL9Qegr_MRNAE8b0L2yG7wG0cPB3FyDrUo). [AI Agents with OpenAI SDK and Python](https://github.com/SarahGhanem/AI-Agents-with-Open-AI-SDK-and-Python) · [AI Sales Agent](https://github.com/SarahGhanem/AI-Sales-Agent).

## الترخيص

Copyright 2026 Mostafa Naeam. ترخيص النص التفسيري الأصلي في `summary.md` ومخرجاته المولّدة فقط هو [CC BY-NC-SA 4.0](LICENSE) ([شرح الترخيص المبسّط](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.en)). لا يشمل الترخيص فيديوهات Sarah Ghanem أو كودها.
