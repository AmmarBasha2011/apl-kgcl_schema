"""مولّد تلقائياً — مكتبة kgcl_schema لـ APL.

مكتبة kgcl_schema للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kgcl_schema، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KGCL_SCHEMA_FUNCS = {
    "كجكل_ستشيما_جرامار_بارسير_بارس": "kgcl_schema.grammar.parser.parse",
    "كجكل_ستشيما_جرامار_بارسير_بارس_أضف_إلى_سوبسيت": "kgcl_schema.grammar.parser.parse_add_to_subset",
    "كجكل_ستشيما_جرامار_بارسير_بارس_أضف_ديفينيتيون": "kgcl_schema.grammar.parser.parse_add_definition",
    "كجكل_ستشيما_جرامار_بارسير_بارس_أضف_لابيل": "kgcl_schema.grammar.parser.parse_add_label",
    "كجكل_ستشيما_جرامار_بارسير_بارس_إنشاء": "kgcl_schema.grammar.parser.parse_create",
    "كجكل_ستشيما_جرامار_بارسير_بارس_إنشاء_سينونيم": "kgcl_schema.grammar.parser.parse_create_synonym",
    "كجكل_ستشيما_جرامار_بارسير_بارس_إنشاء_كلاس": "kgcl_schema.grammar.parser.parse_create_class",
    "كجكل_ستشيما_جرامار_بارسير_بارس_إنشاء_يدج": "kgcl_schema.grammar.parser.parse_create_edge",
    "كجكل_ستشيما_جرامار_بارسير_بارس_احذف": "kgcl_schema.grammar.parser.parse_delete",
    "كجكل_ستشيما_جرامار_بارسير_بارس_احذف_ديفينيتيون": "kgcl_schema.grammar.parser.parse_remove_definition",
    "كجكل_ستشيما_جرامار_بارسير_بارس_احذف_سينونيم": "kgcl_schema.grammar.parser.parse_remove_synonym",
    "كجكل_ستشيما_جرامار_بارسير_بارس_احذف_فروم_سوبسيت": "kgcl_schema.grammar.parser.parse_remove_from_subset",
    "كجكل_ستشيما_جرامار_بارسير_بارس_احذف_يدج": "kgcl_schema.grammar.parser.parse_delete_edge",
    "كجكل_ستشيما_جرامار_بارسير_بارس_تشانج_انوتاتيون": "kgcl_schema.grammar.parser.parse_change_annotation",
    "كجكل_ستشيما_جرامار_بارسير_بارس_تشانج_ديفينيتيون": "kgcl_schema.grammar.parser.parse_change_definition",
    "كجكل_ستشيما_جرامار_بارسير_بارس_تشانج_ريلاتيونشيب": "kgcl_schema.grammar.parser.parse_change_relationship",
    "كجكل_ستشيما_جرامار_بارسير_بارس_تشانج_سينونيم": "kgcl_schema.grammar.parser.parse_change_synonym",
    "كجكل_ستشيما_جرامار_بارسير_بارس_ديبين": "kgcl_schema.grammar.parser.parse_deepen",
    "كجكل_ستشيما_جرامار_بارسير_بارس_رينام": "kgcl_schema.grammar.parser.parse_rename",
    "كجكل_ستشيما_جرامار_بارسير_بارس_ستاتيمينت": "kgcl_schema.grammar.parser.parse_statement",
    "كجكل_ستشيما_جرامار_بارسير_بارس_شالو": "kgcl_schema.grammar.parser.parse_shallow",
    "كجكل_ستشيما_جرامار_بارسير_بارس_موف": "kgcl_schema.grammar.parser.parse_move",
    "كجكل_ستشيما_جرامار_بارسير_بارس_وبسوليت": "kgcl_schema.grammar.parser.parse_obsolete",
    "كجكل_ستشيما_جرامار_بارسير_بارس_ونوبسوليت": "kgcl_schema.grammar.parser.parse_unobsolete",
    "كجكل_ستشيما_جرامار_بارسير_جلب_التالي": "kgcl_schema.grammar.parser.get_next",
    "كجكل_ستشيما_جرامار_بارسير_جلب_توكينس": "kgcl_schema.grammar.parser.get_tokens",
    "كجكل_ستشيما_جرامار_بارسير_جلب_ينتيتي_ريبريسينتاتيون": "kgcl_schema.grammar.parser.get_entity_representation",
    "كجكل_ستشيما_جرامار_بارسير_كونتراكت_وري": "kgcl_schema.grammar.parser.contract_uri",
    "كجكل_ستشيما_جرامار_بارسير_يد_جينيراتور": "kgcl_schema.grammar.parser.id_generator",
    "كجكل_ستشيما_جرامار_بارسير_يكستراكت": "kgcl_schema.grammar.parser.extract",
    "كجكل_ستشيما_جرامار_ريندير_وبيراتيونس_ريندير": "kgcl_schema.grammar.render_operations.render",
    "كجكل_ستشيما_جرامار_ريندير_وبيراتيونس_ريندير_ينتيتي": "kgcl_schema.grammar.render_operations.render_entity",
    "كجكل_ستشيما_ستشيما_جلب_ستشيمافيو": "kgcl_schema.schema.get_schemaview",
    "كجكل_ستشيما_وتيلس_إلى_جسون": "kgcl_schema.utils.to_json",
    "كجكل_ستشيما_وتيلس_إلى_جسونلد": "kgcl_schema.utils.to_jsonld",
    "كجكل_ستشيما_وتيلس_إلى_ردف": "kgcl_schema.utils.to_rdf",
    "كجكل_ستشيما_وتيلس_إلى_يامل": "kgcl_schema.utils.to_yaml",
    "كجكل_ستشيما_وتيلس_اسيجن_أنواع": "kgcl_schema.utils.assign_types",
    "كجكل_ستشيما_وتيلس_جلب_كونتيكست": "kgcl_schema.utils.get_context",
    "كجكل_ستشيما_وتيلس_فروم_جسون": "kgcl_schema.utils.from_json",
    "كجكل_ستشيما_وتيلس_فروم_قاموس": "kgcl_schema.utils.from_dict",
    "كجكل_ستشيما_وتيلس_فروم_يامل": "kgcl_schema.utils.from_yaml",
}

KGCL_SCHEMA_CONSTS = {
}

IMPORT_MODULES = ['kgcl_schema', 'kgcl_schema.grammar.parser', 'kgcl_schema.grammar.render_operations', 'kgcl_schema.schema', 'kgcl_schema.utils']
IMPORT_CHECK = r"(?<![\w.])(?:kgcl_schema)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KGCL_SCHEMA_HELP = [
    "# kgcl_schema - مكتبة kgcl_schema للغة APL",
]

_KGCL_SCHEMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kgcl_schema_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KGCL_SCHEMA_CONSTS:
        return KGCL_SCHEMA_CONSTS[word]
    if word in KGCL_SCHEMA_FUNCS:
        return KGCL_SCHEMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KGCL_SCHEMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KGCL_SCHEMA_TOKEN.sub(_kgcl_schema_replace, text)
