# -*- coding: utf-8 -*-
import json, os
from datetime import date
from kivy.app import App
from kivy.core.text import LabelBase
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput
from kivy.uix.floatlayout import FloatLayout
from kivy.lang import Builder
from kivy.utils import platform

try:
    import arabic_reshaper
    from bidi.algorithm import get_display
    def ar(text):
        shaped = arabic_reshaper.reshape(str(text))
        # على أندرويد محرك النص يعكس الاتجاه بنفسه، فلا نعكسه مرتين
        return shaped if platform == "android" else get_display(shaped)
except ImportError:
    def ar(text): return str(text)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FONT_PATH = os.path.join(BASE_DIR, "arabic.ttf")
if os.path.exists(FONT_PATH):
    LabelBase.register(name="Arabic", fn_regular=FONT_PATH); FONT = "Arabic"
else:
    FONT = "Roboto"

DEPARTMENTS = ["شوكولاتة","حشوات","مطبخ معجنات موالح","تصنيع معمول","تصنيع فيوتين","تعبئة وتغليف","تحميل","استلام خامات"]
CATEGORIES = {
 "إعدادات الشركة": ["بيانات الشركة والترويسة","إدارة الأقسام"],
 "قاعدة البيانات": ["العاملين","المنتجات وأكوادها","الخامات وأكوادها","الموردين المعتمدين","شركة المكافحة","شركة مواد التنظيف"],
 "التشغيل اليومي": ["متابعة الإنتاج","نظافة الموظفين","التنظيف","خطط التنظيف والتحقق","درجات الحرارة","الصلاحيات المفتوحة"],
 "الاستلام والموردين": ["الاستلامات","تقييم الموردين","مكافحة الآفات"],
 "المنتج والتتبع": ["إفراج المنتج التام","التتبع والاستدعاء","المرتجعات","الشكاوى","الفحص المعملي"],
 "عدم المطابقة والتحسين": ["عدم المطابقة","CAPA","التدقيق الداخلي","مراجعة الإدارة","إدارة التغيير"],
 "سلامة الغذاء": ["HACCP","خطة HACCP وتحليل المخاطر","الدفاع الغذائي","الغش الغذائي","ثقافة سلامة الغذاء","الملصقات ومسببات الحساسية","خطط الطوارئ"],
 "إجراءات التشغيل": ["إنشاء إجراء تشغيل","مراجعة الإجراءات"],
 "خطط هاسب": ["إنشاء خطة هاسب","خطط هاسب المحفوظة"],
 "إحصائيات": ["إحصائيات عدم المطابقة","إحصائيات العمليات"],
 "رفع الملفات": ["رفع ملف أو صورة"],
 "مكتبة المواصفات": ["ISO 22000","FSSC 22000","BRCGS","Codex","المواصفات الخليجية GSO","المواصفات المصرية","استخلاص بند المواصفة"],
 "الصيانة والتدريب": ["المعايرة","التدريب","الصيانة والمرافق","سجل الزجاج والأجسام الغريبة"],
}
MODULES = [m for subs in CATEGORIES.values() for m in subs]

MODULE_FIELDS = {
 "بيانات الشركة والترويسة": ["اسم الشركة","الشعار (مسار الصورة)","نظام تكويد السجلات","رقم الإصدار"],
 "إدارة الأقسام": ["اسم القسم الجديد"],
 "عدم المطابقة": ["وصف الحالة","القسم","رقم الثلاجة أو الموقع","مسؤول القسم","واتساب مسؤول القسم","واتساب مسؤول HR","الإجراء التصحيحي"],
 "استخلاص بند المواصفة": ["وصف حالة عدم المطابقة","القسم"],
 "ISO 22000": ["رقم البند","نص البند","التطبيق في المصنع"],
 "FSSC 22000": ["رقم البند","نص البند","التطبيق في المصنع"],
 "BRCGS": ["رقم البند","نص البند","التطبيق في المصنع"],
 "Codex": ["رقم البند","نص البند","التطبيق في المصنع"],
 "المواصفات الخليجية GSO": ["رقم المواصفة","عنوان المواصفة","التطبيق في المصنع"],
 "المواصفات المصرية": ["رقم المواصفة","عنوان المواصفة","التطبيق في المصنع"],
 "إنشاء إجراء تشغيل": ["اسم الإجراء","كود الإجراء","القسم","خطوات التشغيل","المسؤول","تاريخ المراجعة"],
 "إنشاء خطة هاسب": ["اسم المنتج","وصف المنتج","الاستخدام المقصود","مخطط التدفق","تحليل المخاطر","نقاط التحكم الحرجة CCP","الحدود الحرجة","المراقبة","الإجراءات التصحيحية","التحقق","التوثيق والسجلات"],
 "رفع ملف أو صورة": ["وصف الملف","توجيه إلى بند","القسم"],
 "العاملين": ["اسم العامل","كود العامل","القسم","الوردية","رقم كرت الصحة","تاريخ انتهاء كرت الصحة","التاريخ المرضي"],
 "المنتجات وأكوادها": ["اسم المنتج","كود المنتج","خط الإنتاج","مدة الصلاحية","مرفق فاتورة المبيعات"],
 "الخامات وأكوادها": ["اسم الخام","كود الخام","المورد","ظروف التخزين","مدة الصلاحية"],
 "الموردين المعتمدين": ["اسم المورد","الخامات الموردة","معايير الاعتماد","تقييم المورد","تاريخ انتهاء الشهادات"],
 "شركة المكافحة": ["اسم الشركة","الفني المسؤول","بيانات تدريب الفني","مواد المكافحة وداتا شيت","إجراء حالات التعرض"],
 "شركة مواد التنظيف": ["اسم الشركة","المادة","الداتا شيت","تركيز الاستخدام","أماكن الاستخدام"],
 "الاستلامات": ["الخام","كود الخام","المورد","الكمية","رقم التشغيلة","نتيجة الفحص"],
 "التتبع والاستدعاء": ["المنتج","كود المنتج","رقم التشغيلة","رقم فاتورة المبيعات","العميل"],
}
STATUSES = ["مطابق","غير مطابق","قيد المتابعة","مغلق"]
Builder.load_string(f"<SpinnerOption>:\n    font_name: '{FONT}'")

def display_map(values): return {ar(v): v for v in values}


CLAUSE_MAP = [
 (["نظافة","غسيل يد","قفاز","غطاء رأس"], "ISO 22000 بند 8.2 / BRCGS 7.2 - نظافة العاملين"),
 (["حرارة","ثلاجة","تبريد","تجميد"], "ISO 22000 بند 8.5 / BRCGS 4.15 - التحكم في درجات الحرارة"),
 (["آفات","حشرات","قوارض","مصيدة"], "FSSC 22000 / BRCGS 4.14 - مكافحة الآفات"),
 (["تنظيف","تعقيم","كيميائي"], "ISO 22000 بند 8.2 / BRCGS 4.11 - التنظيف والتطهير"),
 (["تتبع","استدعاء","تشغيلة"], "ISO 22000 بند 8.3 / BRCGS 3.9 - التتبع والاستدعاء"),
 (["مورد","خام","استلام"], "ISO 22000 بند 8.2 / BRCGS 3.5 - اعتماد الموردين والاستلام"),
 (["حساسية","ملصق","بيانات"], "BRCGS 5.3 / Codex - مسببات الحساسية والملصقات"),
 (["زجاج","بلاستيك","جسم غريب","معدن"], "BRCGS 4.9 - التحكم في الأجسام الغريبة"),
 (["تدريب","عامل جديد"], "ISO 22000 بند 7.2 / BRCGS 7.1 - التدريب والكفاءة"),
 (["معايرة","ميزان","ترمومتر"], "ISO 22000 بند 8.7 / BRCGS 6.4 - المعايرة"),
]
def extract_clause(text):
    for keys, clause in CLAUSE_MAP:
        if any(k in text for k in keys): return clause
    return "لم يتم التعرف على البند تلقائيًا، راجع مكتبة المواصفات"

class QualityApp(App):
    def build(self):
        self.title = "نظام إدارة الجودة"
        self.data_file = os.path.join(self.user_data_dir, "quality_data.json")
        self.data = self.load_data()
        self.current_module = MODULES[0]
        self.department_map = display_map(self.data.get("_departments", DEPARTMENTS))
        self.status_map = display_map(STATUSES)
        self.expanded = set()

        root = FloatLayout()
        main = BoxLayout(orientation="vertical", padding=12, spacing=10,
                         size_hint=(1,1), pos_hint={"x":0,"y":0})
        top = BoxLayout(size_hint_y=None, height=55, spacing=10, padding=(10,4))
        with top.canvas.before:
            from kivy.graphics import Color, Rectangle
            Color(0.07,0.22,0.37,1)
            self.top_bg = Rectangle(pos=top.pos, size=top.size)
        top.bind(pos=lambda w,v: setattr(self.top_bg,"pos",v),
                 size=lambda w,v: setattr(self.top_bg,"size",v))
        top.add_widget(Label(text=ar("نظام إدارة الجودة وسلامة الغذاء"),
                             font_name=FONT, font_size=20, color=(1,1,1,1)))
        menu_btn = Button(text="☰", font_size=26, size_hint_x=None, width=60,
                          background_normal="", background_color=(0.07,0.22,0.37,1))
        menu_btn.bind(on_press=lambda *_: self.toggle_drawer())
        top.add_widget(menu_btn)
        main.add_widget(top)
        self.page_title = Label(text=ar(self.current_module), font_name=FONT,
                                font_size=24, size_hint_y=None, height=50)
        main.add_widget(self.page_title)
        self.dashboard = Label(text=ar(self.dashboard_text()), font_name=FONT,
                               font_size=17, size_hint_y=None, height=70,
                               color=(0.07,0.22,0.37,1))
        main.add_widget(self.dashboard)
        self.departments = self.data.get("_departments", DEPARTMENTS)
        self.department = Spinner(text=ar(self.departments[0]),
            values=[ar(d) for d in self.departments], font_name=FONT,
            size_hint_y=None, height=55)
        main.add_widget(self.department)
        self.fields_box = BoxLayout(orientation="vertical", spacing=8,
                                    size_hint_y=None)
        self.fields_box.bind(minimum_height=self.fields_box.setter("height"))
        fields_scroll = ScrollView(size_hint_y=None, height=280)
        fields_scroll.add_widget(self.fields_box)
        main.add_widget(fields_scroll)
        self.field_inputs = {}
        self.build_fields()
        self.status = Spinner(text=ar("قيد المتابعة"),
            values=[ar(s) for s in STATUSES], font_name=FONT,
            size_hint_y=None, height=55)
        main.add_widget(self.status)
        save_btn = Button(text=ar("حفظ السجل"), font_name=FONT,
                          size_hint_y=None, height=60, background_normal="",
                          background_color=(0.09,0.55,0.35,1))
        save_btn.bind(on_press=self.save_record)
        main.add_widget(save_btn)
        btns = BoxLayout(size_hint_y=None, height=55, spacing=8)
        for label, ext in [("تصدير Word","doc"),("تصدير PDF","pdf"),("تصدير Excel","csv")]:
            b = Button(text=ar(label), font_name=FONT)
            b.bind(on_press=lambda *_, e=ext: self.export_page(e))
            btns.add_widget(b)
        wa_btn = Button(text=ar("إرسال واتساب"), font_name=FONT)
        wa_btn.bind(on_press=lambda *_: self.send_whatsapp())
        btns.add_widget(wa_btn)
        file_btn = Button(text=ar("اختيار ملف / كاميرا"), font_name=FONT)
        file_btn.bind(on_press=lambda *_: self.choose_file())
        btns.add_widget(file_btn)
        main.add_widget(btns)
        self.output = Label(text=ar(self.module_summary()), font_name=FONT,
                            valign="top", size_hint_y=None, height=600)
        self.output.bind(texture_size=self.output.setter("size"))
        scroll = ScrollView(); scroll.add_widget(self.output)
        main.add_widget(scroll)
        root.add_widget(main)

        # القائمة الجانبية المخفية على اليمين
        self.drawer = BoxLayout(orientation="vertical", padding=8, spacing=6,
            size_hint=(0.78,1), pos_hint={"right":1.78,"y":0})
        with self.drawer.canvas.before:
            from kivy.graphics import Color, Rectangle
            Color(0.12,0.12,0.14,1)
            self.drawer_bg = Rectangle(pos=self.drawer.pos, size=self.drawer.size)
        self.drawer.bind(pos=lambda w,v: setattr(self.drawer_bg,"pos",v),
                         size=lambda w,v: setattr(self.drawer_bg,"size",v))
        self.drawer_scroll = ScrollView()
        self.drawer_box = BoxLayout(orientation="vertical", spacing=6,
                                    size_hint_y=None)
        self.drawer_box.bind(minimum_height=self.drawer_box.setter("height"))
        self.drawer_scroll.add_widget(self.drawer_box)
        self.drawer.add_widget(self.drawer_scroll)
        root.add_widget(self.drawer)
        self.drawer_open = False
        self.build_drawer()
        return root

    def build_drawer(self):
        self.drawer_box.clear_widgets()
        for cat, subs in CATEGORIES.items():
            btn = Button(text=ar(cat + ("  ▾" if cat in self.expanded else "  ▸")),
                         font_name=FONT, size_hint_y=None, height=58,
                         background_normal="",
                         background_color=(0.15,0.36,0.59,1) if cat in self.expanded else (0.19,0.28,0.41,1))
            btn.bind(on_press=lambda *_ , c=cat: self.toggle_category(c))
            self.drawer_box.add_widget(btn)
            if cat in self.expanded:
                for sub in subs:
                    sbtn = Button(text=ar("   " + sub), font_name=FONT,
                                  size_hint_y=None, height=50, background_normal="",
                                  background_color=(0.24,0.28,0.35,1))
                    sbtn.bind(on_press=lambda *_, m=sub: self.open_module(m))
                    self.drawer_box.add_widget(sbtn)

    def toggle_category(self, cat):
        self.expanded.discard(cat) if cat in self.expanded else self.expanded.add(cat)
        self.build_drawer()

    def toggle_drawer(self):
        from kivy.animation import Animation
        self.drawer_open = not self.drawer_open
        target = {"right":1,"y":0} if self.drawer_open else {"right":1.78,"y":0}
        Animation(pos_hint=target, duration=0.25, t="out_cubic").start(self.drawer)

    def build_fields(self):
        self.fields_box.clear_widgets(); self.field_inputs = {}
        names = MODULE_FIELDS.get(self.current_module,
                                  ["العنوان / اسم المنتج أو الحالة","التفاصيل / آلية التصحيح"])
        for name in names:
            inp = TextInput(hint_text=ar(name), font_name=FONT,
                            multiline=False, size_hint_y=None, height=52)
            self.field_inputs[name] = inp
            self.fields_box.add_widget(inp)

    def open_module(self, module):
        self.current_module = module
        self.page_title.text = ar(module)
        self.build_fields()
        self.output.text = ar(self.module_summary())
        self.toggle_drawer()


    def export_page(self, ext):
        records = self.data.get(self.current_module, [])
        company = (self.data.get("بيانات الشركة والترويسة") or [{}])[-1].get("fields",{})
        lines = [company.get("اسم الشركة",""), f"نظام التكويد: {company.get('نظام تكويد السجلات','QP/QF')}",
                 f"رقم الإصدار: {company.get('رقم الإصدار','1')}", self.current_module]
        for r in records:
            lines.append(str(r.get("fields", r)))
        path = os.path.join(self.user_data_dir, f"{self.current_module}.{ext}")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        self.output.text = ar(f"تم التصدير إلى {path}")

    def choose_file(self):
        from kivy.uix.filechooser import FileChooserListView
        from kivy.uix.popup import Popup
        chooser = FileChooserListView(path=self.user_data_dir)
        popup = Popup(title=ar("اختيار ملف أو صورة"), content=chooser,
                      size_hint=(0.95,0.9))
        chooser.bind(on_submit=lambda c, sel, *_: self.file_chosen(sel, popup))
        popup.open()

    def file_chosen(self, selection, popup):
        popup.dismiss()
        if selection:
            self.output.text = ar(f"تم اختيار الملف: {selection[0]}")


    def send_whatsapp(self):
        import urllib.parse, webbrowser
        fields = {k: i.text.strip() for k,i in self.field_inputs.items()}
        msg = ("حالة عدم مطابقة\n" + "\n".join(f"{k}: {v}" for k,v in fields.items() if v)
               + "\nبند المواصفة: " + extract_clause(str(fields))
               + "\nموجهة من قسم إدارة الجودة وسلامة الغذاء")
        for key in ("واتساب مسؤول القسم","واتساب مسؤول HR"):
            number = fields.get(key,"").replace("+","").replace(" ","")
            if number:
                webbrowser.open(f"https://wa.me/{number}?text=" + urllib.parse.quote(msg))
        self.output.text = ar("تم فتح واتساب للإرسال لمسؤول القسم ومسؤول HR")

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, encoding="utf-8") as f: return json.load(f)
        return {m: [] for m in MODULES}

    def dashboard_text(self):
        all_recs=[r for v in self.data.values() for r in v]
        closed=sum(1 for r in all_recs if r.get("status")=="مغلق")
        opened=sum(1 for r in all_recs if r.get("status") in ("غير مطابق","قيد المتابعة"))
        return f"إجمالي السجلات: {len(all_recs)}   |   مفتوحة: {opened}   |   مغلقة: {closed}"

    def module_summary(self):
        if self.current_module.startswith("إحصائيات"):
            all_recs = [r for v in self.data.values() for r in v]
            closed = sum(1 for r in all_recs if r.get("status")=="مغلق")
            opened = sum(1 for r in all_recs if r.get("status") in ("غير مطابق","قيد المتابعة"))
            total = len(all_recs)
            rate = round(closed/total*100) if total else 0
            return f"إجمالي الحالات: {total}\nالمغلقة: {closed}\nالمفتوحة والمعلقة: {opened}\nنسبة التحسن: {rate}%"
        records = self.data.get(self.current_module, [])
        if not records: return "لا توجد سجلات في هذه الصفحة بعد."
        lines = [f"سجلات {self.current_module}: {len(records)}"]
        for r in records[-10:]:
            lines.append(f"- {r.get('date','')} | {r.get('department','')} | {r.get('title','')} | {r.get('status','')}")
        return "\n".join(lines)

    def save_record(self, *_):
        record = {"date": str(date.today()),
            "department": self.department_map.get(self.department.text, self.department.text),
            "title": next((i.text.strip() for i in self.field_inputs.values() if i.text.strip()), ""),
            "fields": {k: i.text.strip() for k,i in self.field_inputs.items()},
            "status": self.status_map.get(self.status.text, self.status.text)}
        if not record["title"]:
            self.output.text = ar("اكتب العنوان أولًا."); return
        self.data.setdefault(self.current_module, []).append(record)
        if self.current_module == "إدارة الأقسام" and record["title"]:
            deps = self.data.setdefault("_departments", list(DEPARTMENTS))
            if record["title"] not in deps: deps.append(record["title"])
            self.departments = deps
            self.department.values = [ar(d) for d in deps]
            self.department_map = display_map(deps)
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
        for i in self.field_inputs.values(): i.text = ""
        extra = ""
        if self.current_module in ("عدم المطابقة","استخلاص بند المواصفة"):
            extra = "\nبند المواصفة المعني: " + extract_clause(record["title"] + " " + str(record.get("fields",{})))
        self.dashboard.text = ar(self.dashboard_text())
        self.output.text = ar("تم الحفظ." + extra + "\n\n" + self.module_summary())

if __name__ == "__main__":
    QualityApp().run()
