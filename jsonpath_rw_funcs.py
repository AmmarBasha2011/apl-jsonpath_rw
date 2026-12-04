"""مولّد تلقائياً — مكتبة jsonpath_rw لـ APL.

مكتبة jsonpath_rw للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonpath_rw، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONPATH_RW_FUNCS = {
    "جسونباث_رو_بارسير_بارس": "jsonpath_rw.parser.parse",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير": "jsonpath_rw.parser.JsonPathParser",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_بارينس": "jsonpath_rw.parser.JsonPathParser.p_jsonpath_parens",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_بينوب": "jsonpath_rw.parser.JsonPathParser.p_jsonpath_binop",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_سليسيبراكيتس": "jsonpath_rw.parser.JsonPathParser.p_jsonpath_child_slicebrackets",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_فيلدبراكيتس": "jsonpath_rw.parser.JsonPathParser.p_jsonpath_child_fieldbrackets",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_يدكسبراكيتس": "jsonpath_rw.parser.JsonPathParser.p_jsonpath_child_idxbrackets",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_روت": "jsonpath_rw.parser.JsonPathParser.p_jsonpath_root",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_شريحة": "jsonpath_rw.parser.JsonPathParser.p_jsonpath_slice",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_فيلدبراكيتس": "jsonpath_rw.parser.JsonPathParser.p_jsonpath_fieldbrackets",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_فيلدس": "jsonpath_rw.parser.JsonPathParser.p_jsonpath_fields",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_ناميد_وبيراتور": "jsonpath_rw.parser.JsonPathParser.p_jsonpath_named_operator",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_يدكس": "jsonpath_rw.parser.JsonPathParser.p_jsonpath_idx",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_خطأ": "jsonpath_rw.parser.JsonPathParser.p_error",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_شريحة": "jsonpath_rw.parser.JsonPathParser.p_slice",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_شريحة_أي": "jsonpath_rw.parser.JsonPathParser.p_slice_any",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_فيلدس_فاصلة": "jsonpath_rw.parser.JsonPathParser.p_fields_comma",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_فيلدس_ور_أي": "jsonpath_rw.parser.JsonPathParser.p_fields_or_any",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_فيلدس_يد": "jsonpath_rw.parser.JsonPathParser.p_fields_id",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_ميب_صحيح": "jsonpath_rw.parser.JsonPathParser.p_maybe_int",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_يدكس": "jsonpath_rw.parser.JsonPathParser.p_idx",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_يمبتي": "jsonpath_rw.parser.JsonPathParser.p_empty",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_بارس": "jsonpath_rw.parser.JsonPathParser.parse",
    "جسونباث_رو_بارسير_جسون_مسار_بارسير_بارس_توكين_تدفق": "jsonpath_rw.parser.JsonPathParser.parse_token_stream",
    "جسونباث_رو_بارسير_مكرر_إلى_توكين_تدفق": "jsonpath_rw.parser.IteratorToTokenStream",
    "جسونباث_رو_بارسير_مكرر_إلى_توكين_تدفق_توكين": "jsonpath_rw.parser.IteratorToTokenStream.token",
    "جسونباث_رو_بين_جسونباث_برينت_مطابقات": "jsonpath_rw.bin.jsonpath.print_matches",
    "جسونباث_رو_بين_جسونباث_جد_مطابقات_فور_ملف": "jsonpath_rw.bin.jsonpath.find_matches_for_file",
    "جسونباث_رو_بين_جسونباث_مين": "jsonpath_rw.bin.jsonpath.main",
    "جسونباث_رو_بين_جسونباث_ينتري_بوينت": "jsonpath_rw.bin.jsonpath.entry_point",
    "جسونباث_رو_جسونباث_JSON_مسار": "jsonpath_rw.jsonpath.JSONPath",
    "جسونباث_رو_جسونباث_JSON_مسار_تشيلد": "jsonpath_rw.jsonpath.JSONPath.child",
    "جسونباث_رو_جسونباث_JSON_مسار_جد": "jsonpath_rw.jsonpath.JSONPath.find",
    "جسونباث_رو_جسونباث_JSON_مسار_حدّث": "jsonpath_rw.jsonpath.JSONPath.update",
    "جسونباث_رو_جسونباث_JSON_مسار_ماك_داتوم": "jsonpath_rw.jsonpath.JSONPath.make_datum",
    "جسونباث_رو_جسونباث_اتحاد": "jsonpath_rw.jsonpath.Union",
    "جسونباث_رو_جسونباث_اتحاد_جد": "jsonpath_rw.jsonpath.Union.find",
    "جسونباث_رو_جسونباث_اتحاد_هل_سينجولار": "jsonpath_rw.jsonpath.Union.is_singular",
    "جسونباث_رو_جسونباث_اوتو_يد_فور_داتوم": "jsonpath_rw.jsonpath.AutoIdForDatum",
    "جسونباث_رو_جسونباث_اوتو_يد_فور_داتوم_ين_كونتيكست": "jsonpath_rw.jsonpath.AutoIdForDatum.in_context",
    "جسونباث_رو_جسونباث_بارينت": "jsonpath_rw.jsonpath.Parent",
    "جسونباث_رو_جسونباث_بارينت_جد": "jsonpath_rw.jsonpath.Parent.find",
    "جسونباث_رو_جسونباث_تشيلد": "jsonpath_rw.jsonpath.Child",
    "جسونباث_رو_جسونباث_تشيلد_جد": "jsonpath_rw.jsonpath.Child.find",
    "جسونباث_رو_جسونباث_ثيس": "jsonpath_rw.jsonpath.This",
    "جسونباث_رو_جسونباث_ثيس_جد": "jsonpath_rw.jsonpath.This.find",
    "جسونباث_رو_جسونباث_ثيس_حدّث": "jsonpath_rw.jsonpath.This.update",
    "جسونباث_رو_جسونباث_داتوم_ين_كونتيكست": "jsonpath_rw.jsonpath.DatumInContext",
    "جسونباث_رو_جسونباث_داتوم_ين_كونتيكست_وراب": "jsonpath_rw.jsonpath.DatumInContext.wrap",
    "جسونباث_رو_جسونباث_داتوم_ين_كونتيكست_ين_كونتيكست": "jsonpath_rw.jsonpath.DatumInContext.in_context",
    "جسونباث_رو_جسونباث_ديسيندانتس": "jsonpath_rw.jsonpath.Descendants",
    "جسونباث_رو_جسونباث_ديسيندانتس_جد": "jsonpath_rw.jsonpath.Descendants.find",
    "جسونباث_رو_جسونباث_ديسيندانتس_هل_سينجولار": "jsonpath_rw.jsonpath.Descendants.is_singular",
    "جسونباث_رو_جسونباث_روت": "jsonpath_rw.jsonpath.Root",
    "جسونباث_رو_جسونباث_روت_جد": "jsonpath_rw.jsonpath.Root.find",
    "جسونباث_رو_جسونباث_روت_حدّث": "jsonpath_rw.jsonpath.Root.update",
    "جسونباث_رو_جسونباث_شريحة": "jsonpath_rw.jsonpath.Slice",
    "جسونباث_رو_جسونباث_شريحة_جد": "jsonpath_rw.jsonpath.Slice.find",
    "جسونباث_رو_جسونباث_فهرس": "jsonpath_rw.jsonpath.Index",
    "جسونباث_رو_جسونباث_فهرس_جد": "jsonpath_rw.jsonpath.Index.find",
    "جسونباث_رو_جسونباث_فيلدس": "jsonpath_rw.jsonpath.Fields",
    "جسونباث_رو_جسونباث_فيلدس_جد": "jsonpath_rw.jsonpath.Fields.find",
    "جسونباث_رو_جسونباث_فيلدس_جلب_فيلد_داتوم": "jsonpath_rw.jsonpath.Fields.get_field_datum",
    "جسونباث_رو_جسونباث_فيلدس_ريفيد_فيلدس": "jsonpath_rw.jsonpath.Fields.reified_fields",
    "جسونباث_رو_جسونباث_وهير": "jsonpath_rw.jsonpath.Where",
    "جسونباث_رو_جسونباث_وهير_جد": "jsonpath_rw.jsonpath.Where.find",
    "جسونباث_رو_جسونباث_ينتيرسيكت": "jsonpath_rw.jsonpath.Intersect",
    "جسونباث_رو_جسونباث_ينتيرسيكت_جد": "jsonpath_rw.jsonpath.Intersect.find",
    "جسونباث_رو_جسونباث_ينتيرسيكت_هل_سينجولار": "jsonpath_rw.jsonpath.Intersect.is_singular",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير": "jsonpath_rw.lexer.JsonPathLexer",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_ID": "jsonpath_rw.lexer.JsonPathLexer.t_ID",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_باكوت": "jsonpath_rw.lexer.JsonPathLexer.t_backquote",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_باكوت_خطأ": "jsonpath_rw.lexer.JsonPathLexer.t_backquote_error",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_باكوت_كونتينت": "jsonpath_rw.lexer.JsonPathLexer.t_backquote_content",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_باكوت_نهاية": "jsonpath_rw.lexer.JsonPathLexer.t_backquote_end",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_باكوت_يسكاب": "jsonpath_rw.lexer.JsonPathLexer.t_backquote_escape",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_خطأ": "jsonpath_rw.lexer.JsonPathLexer.t_error",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت": "jsonpath_rw.lexer.JsonPathLexer.t_doublequote",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_خطأ": "jsonpath_rw.lexer.JsonPathLexer.t_doublequote_error",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_كونتينت": "jsonpath_rw.lexer.JsonPathLexer.t_doublequote_content",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_نهاية": "jsonpath_rw.lexer.JsonPathLexer.t_doublequote_end",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_يسكاب": "jsonpath_rw.lexer.JsonPathLexer.t_doublequote_escape",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_رقم": "jsonpath_rw.lexer.JsonPathLexer.t_NUMBER",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت": "jsonpath_rw.lexer.JsonPathLexer.t_singlequote",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_خطأ": "jsonpath_rw.lexer.JsonPathLexer.t_singlequote_error",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_كونتينت": "jsonpath_rw.lexer.JsonPathLexer.t_singlequote_content",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_نهاية": "jsonpath_rw.lexer.JsonPathLexer.t_singlequote_end",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_يسكاب": "jsonpath_rw.lexer.JsonPathLexer.t_singlequote_escape",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_نيولين": "jsonpath_rw.lexer.JsonPathLexer.t_newline",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_توكينيز": "jsonpath_rw.lexer.JsonPathLexer.tokenize",
    "جسونباث_رو_ليكسير_جسون_مسار_ليكسير_خطأ": "jsonpath_rw.lexer.JsonPathLexerError",
}

JSONPATH_RW_CONSTS = {
}

IMPORT_MODULES = ['jsonpath_rw', 'jsonpath_rw.bin.jsonpath', 'jsonpath_rw.jsonpath', 'jsonpath_rw.lexer', 'jsonpath_rw.parser']
IMPORT_CHECK = r"(?<![\w.])(?:jsonpath_rw)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONPATH_RW_HELP = [
    "# jsonpath_rw - مكتبة jsonpath_rw للغة APL",
]

_JSONPATH_RW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonpath_rw_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONPATH_RW_CONSTS:
        return JSONPATH_RW_CONSTS[word]
    if word in JSONPATH_RW_FUNCS:
        return JSONPATH_RW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONPATH_RW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONPATH_RW_TOKEN.sub(_jsonpath_rw_replace, text)
