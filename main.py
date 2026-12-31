# -*- coding: utf-8 -*-
"""
نظام إدارة الجودة وسلامة الغذاء - تطبيق Kivy (30 وحدة)
متوافق مع متطلبات ISO 22000 وFSSC 22000 وBRCGS وCodex.

التشغيل على الكمبيوتر للتجربة:
    pip install kivy arabic-reshaper python-bidi
    python main.py

ملحوظة العربي: Kivy لا يشكّل الحروف العربية بنفسه، لذلك نستخدم
arabic_reshaper + python-bidi لعرض النص متصلًا وبالاتجاه الصحيح،
مع خط arabic.ttf الموجود في نفس مجلد المشروع.
القيم المحفوظة في ملف البيانات تبقى عربية عادية (غير معكوسة).
"""
import json
import os
from datetime import date

from kivy.app import App
from kivy.core.text import LabelBase
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.lang import Builder
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput

try:
    import arabic_reshaper
    from bidi.algorithm import get_display

    def ar(text):
        """نص عربي جاهز للعرض في Kivy: حروف متصلة واتجاه صحيح."""
        return get_display(arabic_reshaper.reshape(str(text)))
except ImportError:  # لو المكتبتين مش مثبتين، التطبيق يشتغل برضه
    def ar(text):
        return str(text)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FONT_PATH = os.path.join(BASE_DIR, "arabic.ttf")
if os.path.exists(FONT_PATH):
    LabelBase.register(name="Arabic", fn_regular=FONT_PATH)
    FONT = "Arabic"
else:
    FONT = "Roboto"  # خط Kivy الافتراضي، قد لا يعرض العربي جيدًا

DEPARTMENTS = ["شوكولاتة", "حشوات", "مطبخ معجنات موالح", "تصنيع معمول",
               "تصنيع فيوتين", "تعبئة وتغليف", "تحميل", "استلام خامات"]

# نفس وحدات نسخة التليفون ونسخة Muse بعد تحديث التوافق مع المواصفات
MODULES = [
    # التشغيل اليومي
    "متابعة الإنتاج", "نظافة الموظفين", "مكافحة الآفات", "التنظيف",
    "خطط التنظيف والتحقق", "الاستلامات", "تقييم الموردين", "المرتجعات",
    "إفراج المنتج التام", "التتبع والاستدعاء", "عدم المطابقة",
    "الفحص المعملي", "درجات الحرارة", "المعايرة", "الصلاحيات المفتوحة",
    "التدريب", "الشكاوى",
    # التوافق مع ISO 22000 / FSSC 22000 / BRCGS / Codex
    "HACCP", "خطة HACCP وتحليل المخاطر", "الدفاع الغذائي",
    "الغش الغذائي", "ثقافة سلامة الغذاء", "CAPA", "التدقيق الداخلي",
    "مراجعة الإدارة", "إدارة التغيير", "خطط الطوارئ",
    "الملصقات ومسببات الحساسية", "الصيانة والمرافق",
    "سجل الزجاج والأجسام الغريبة",
]  # المجموع: 30 وحدة

STATUSES = ["مطابق", "غير مطابق", "قيد المتابعة", "مغلق"]


# خيارات القائمة المنسدلة بنفس الخط العربي، وإلا ظهرت مربعات
Builder.load_string(f"<SpinnerOption>:\n    font_name: '{FONT}'")


def display_map(values):
    """خريطة من النص المعروض (المشكّل) إلى القيمة الأصلية للحفظ."""
    return {ar(v): v for v in values}


class QualityApp(App):
    def build(self):
        self.title = "نظام إدارة الجودة"
        self.data_file = os.path.join(self.user_data_dir, "quality_data.json")
        self.data = self.load_data()
        self.module_map = display_map(MODULES)
        self.department_map = display_map(DEPARTMENTS)
        self.status_map = display_map(STATUSES)

        root = BoxLayout(orientation="vertical", padding=12, spacing=10)
        root.add_widget(Label(text=ar("نظام إدارة الجودة وسلامة الغذاء"),
                              font_name=FONT, size_hint_y=None, height=50,
                              font_size=22))
        self.module = Spinner(text=ar(MODULES[0]),
                              values=[ar(m) for m in MODULES],
                              font_name=FONT, size_hint_y=None, height=55 )
        self.department = Spinner(text=ar(DEPARTMENTS[0]),
                                  values=[ar(d) for d in DEPARTMENTS],
                                  font_name=FONT, size_hint_y=None, height=55 )
        self.title_input = TextInput(
            hint_text=ar("العنوان / اسم المنتج أو الحالة"),
            font_name=FONT, multiline=False, size_hint_y=None, height=55)
        self.details_input = TextInput(
            hint_text=ar("التفاصيل / آلية التصحيح"),
            font_name=FONT, size_hint_y=None, height=90)
        self.status = Spinner(text=ar("قيد المتابعة"),
                              values=[ar(s) for s in STATUSES],
                              font_name=FONT, size_hint_y=None, height=55 )
        save_btn = Button(text=ar("حفظ السجل"), font_name=FONT,
                          size_hint_y=None, height=60)
        save_btn.bind(on_press=self.save_record)
        self.output = Label(text=ar(self.summary()), font_name=FONT,
                            valign="top", size_hint_y=None, height=600)
        self.output.bind(texture_size=self.output.setter("size"))
        scroll = ScrollView()
        scroll.add_widget(self.output)

        for widget in (self.module, self.department, self.title_input,
                       self.details_input, self.status, save_btn, scroll):
            root.add_widget(widget)
        return root

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, encoding="utf-8") as f:
                return json.load(f)
        return {m: [] for m in MODULES}

    def save_record(self, *_):
        # نرجع من النص المعروض المشكّل إلى القيمة العربية الأصلية
        module = self.module_map.get(self.module.text, self.module.text)
        record = {
            "date": str(date.today()),
            "department": self.department_map.get(
                self.department.text, self.department.text),
            "title": self.title_input.text.strip(),
            "details": self.details_input.text.strip(),
            "status": self.status_map.get(
                self.status.text, self.status.text),
        }
        if not record["title"]:
            self.output.text = ar("اكتب العنوان أولًا.")
            return
        self.data.setdefault(module, []).append(record)
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
        self.title_input.text = ""
        self.details_input.text = ""
        self.output.text = ar("تم الحفظ.\n\n" + self.summary())

    def summary(self):
        lines = ["ملخص السجلات:"]
        for module in MODULES:
            count = len(self.data.get(module, []))
            if count:
                lines.append(f"- {module}: {count}")
        return "\n".join(lines) if len(lines) > 1 else "لا توجد سجلات بعد."


if __name__ == "__main__":
    QualityApp().run()
