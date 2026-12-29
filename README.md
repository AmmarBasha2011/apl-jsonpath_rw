Last updated: 2026-12-04

# مكتبة jsonpath_rw للغة APL

مكتبة jsonpath_rw للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsonpath_rw`.

## التثبيت

```
عمار مكتبة تحميل jsonpath_rw
```

أو من داخل مشروعك:

```apl
استورد jsonpath_rw
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsonpath_rw`، فلازم تكون متسطبة:

```
pip install jsonpath-rw
```

## الكلمات اللي بتضيفها

**91 عنصراً عربياً** (الدوال: 91، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسونباث_رو_بارسير_بارس` | `jsonpath_rw.parser.parse` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير` | `jsonpath_rw.parser.JsonPathParser` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_بارينس` | `jsonpath_rw.parser.JsonPathParser.p_jsonpath_parens` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_بينوب` | `jsonpath_rw.parser.JsonPathParser.p_jsonpath_binop` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_سليسيبراكيتس` | `jsonpath_rw.parser.JsonPathParser.p_jsonpath_child_slicebrackets` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_فيلدبراكيتس` | `jsonpath_rw.parser.JsonPathParser.p_jsonpath_child_fieldbrackets` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_تشيلد_يدكسبراكيتس` | `jsonpath_rw.parser.JsonPathParser.p_jsonpath_child_idxbrackets` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_روت` | `jsonpath_rw.parser.JsonPathParser.p_jsonpath_root` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_شريحة` | `jsonpath_rw.parser.JsonPathParser.p_jsonpath_slice` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_فيلدبراكيتس` | `jsonpath_rw.parser.JsonPathParser.p_jsonpath_fieldbrackets` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_فيلدس` | `jsonpath_rw.parser.JsonPathParser.p_jsonpath_fields` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_ناميد_وبيراتور` | `jsonpath_rw.parser.JsonPathParser.p_jsonpath_named_operator` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_جسونباث_يدكس` | `jsonpath_rw.parser.JsonPathParser.p_jsonpath_idx` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_خطأ` | `jsonpath_rw.parser.JsonPathParser.p_error` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_شريحة` | `jsonpath_rw.parser.JsonPathParser.p_slice` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_شريحة_أي` | `jsonpath_rw.parser.JsonPathParser.p_slice_any` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_فيلدس_فاصلة` | `jsonpath_rw.parser.JsonPathParser.p_fields_comma` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_فيلدس_ور_أي` | `jsonpath_rw.parser.JsonPathParser.p_fields_or_any` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_فيلدس_يد` | `jsonpath_rw.parser.JsonPathParser.p_fields_id` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_ميب_صحيح` | `jsonpath_rw.parser.JsonPathParser.p_maybe_int` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_يدكس` | `jsonpath_rw.parser.JsonPathParser.p_idx` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_ب_يمبتي` | `jsonpath_rw.parser.JsonPathParser.p_empty` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_بارس` | `jsonpath_rw.parser.JsonPathParser.parse` | دالة |
| `جسونباث_رو_بارسير_جسون_مسار_بارسير_بارس_توكين_تدفق` | `jsonpath_rw.parser.JsonPathParser.parse_token_stream` | دالة |
| `جسونباث_رو_بارسير_مكرر_إلى_توكين_تدفق` | `jsonpath_rw.parser.IteratorToTokenStream` | دالة |
| `جسونباث_رو_بارسير_مكرر_إلى_توكين_تدفق_توكين` | `jsonpath_rw.parser.IteratorToTokenStream.token` | دالة |
| `جسونباث_رو_بين_جسونباث_برينت_مطابقات` | `jsonpath_rw.bin.jsonpath.print_matches` | دالة |
| `جسونباث_رو_بين_جسونباث_جد_مطابقات_فور_ملف` | `jsonpath_rw.bin.jsonpath.find_matches_for_file` | دالة |
| `جسونباث_رو_بين_جسونباث_مين` | `jsonpath_rw.bin.jsonpath.main` | دالة |
| `جسونباث_رو_بين_جسونباث_ينتري_بوينت` | `jsonpath_rw.bin.jsonpath.entry_point` | دالة |
| `جسونباث_رو_جسونباث_JSON_مسار` | `jsonpath_rw.jsonpath.JSONPath` | دالة |
| `جسونباث_رو_جسونباث_JSON_مسار_تشيلد` | `jsonpath_rw.jsonpath.JSONPath.child` | دالة |
| `جسونباث_رو_جسونباث_JSON_مسار_جد` | `jsonpath_rw.jsonpath.JSONPath.find` | دالة |
| `جسونباث_رو_جسونباث_JSON_مسار_حدّث` | `jsonpath_rw.jsonpath.JSONPath.update` | دالة |
| `جسونباث_رو_جسونباث_JSON_مسار_ماك_داتوم` | `jsonpath_rw.jsonpath.JSONPath.make_datum` | دالة |
| `جسونباث_رو_جسونباث_اتحاد` | `jsonpath_rw.jsonpath.Union` | دالة |
| `جسونباث_رو_جسونباث_اتحاد_جد` | `jsonpath_rw.jsonpath.Union.find` | دالة |
| `جسونباث_رو_جسونباث_اتحاد_هل_سينجولار` | `jsonpath_rw.jsonpath.Union.is_singular` | دالة |
| `جسونباث_رو_جسونباث_اوتو_يد_فور_داتوم` | `jsonpath_rw.jsonpath.AutoIdForDatum` | دالة |
| `جسونباث_رو_جسونباث_اوتو_يد_فور_داتوم_ين_كونتيكست` | `jsonpath_rw.jsonpath.AutoIdForDatum.in_context` | دالة |
| `جسونباث_رو_جسونباث_بارينت` | `jsonpath_rw.jsonpath.Parent` | دالة |
| `جسونباث_رو_جسونباث_بارينت_جد` | `jsonpath_rw.jsonpath.Parent.find` | دالة |
| `جسونباث_رو_جسونباث_تشيلد` | `jsonpath_rw.jsonpath.Child` | دالة |
| `جسونباث_رو_جسونباث_تشيلد_جد` | `jsonpath_rw.jsonpath.Child.find` | دالة |
| `جسونباث_رو_جسونباث_ثيس` | `jsonpath_rw.jsonpath.This` | دالة |
| `جسونباث_رو_جسونباث_ثيس_جد` | `jsonpath_rw.jsonpath.This.find` | دالة |
| `جسونباث_رو_جسونباث_ثيس_حدّث` | `jsonpath_rw.jsonpath.This.update` | دالة |
| `جسونباث_رو_جسونباث_داتوم_ين_كونتيكست` | `jsonpath_rw.jsonpath.DatumInContext` | دالة |
| `جسونباث_رو_جسونباث_داتوم_ين_كونتيكست_وراب` | `jsonpath_rw.jsonpath.DatumInContext.wrap` | دالة |
| `جسونباث_رو_جسونباث_داتوم_ين_كونتيكست_ين_كونتيكست` | `jsonpath_rw.jsonpath.DatumInContext.in_context` | دالة |
| `جسونباث_رو_جسونباث_ديسيندانتس` | `jsonpath_rw.jsonpath.Descendants` | دالة |
| `جسونباث_رو_جسونباث_ديسيندانتس_جد` | `jsonpath_rw.jsonpath.Descendants.find` | دالة |
| `جسونباث_رو_جسونباث_ديسيندانتس_هل_سينجولار` | `jsonpath_rw.jsonpath.Descendants.is_singular` | دالة |
| `جسونباث_رو_جسونباث_روت` | `jsonpath_rw.jsonpath.Root` | دالة |
| `جسونباث_رو_جسونباث_روت_جد` | `jsonpath_rw.jsonpath.Root.find` | دالة |
| `جسونباث_رو_جسونباث_روت_حدّث` | `jsonpath_rw.jsonpath.Root.update` | دالة |
| `جسونباث_رو_جسونباث_شريحة` | `jsonpath_rw.jsonpath.Slice` | دالة |
| `جسونباث_رو_جسونباث_شريحة_جد` | `jsonpath_rw.jsonpath.Slice.find` | دالة |
| `جسونباث_رو_جسونباث_فهرس` | `jsonpath_rw.jsonpath.Index` | دالة |
| `جسونباث_رو_جسونباث_فهرس_جد` | `jsonpath_rw.jsonpath.Index.find` | دالة |
| `جسونباث_رو_جسونباث_فيلدس` | `jsonpath_rw.jsonpath.Fields` | دالة |
| `جسونباث_رو_جسونباث_فيلدس_جد` | `jsonpath_rw.jsonpath.Fields.find` | دالة |
| `جسونباث_رو_جسونباث_فيلدس_جلب_فيلد_داتوم` | `jsonpath_rw.jsonpath.Fields.get_field_datum` | دالة |
| `جسونباث_رو_جسونباث_فيلدس_ريفيد_فيلدس` | `jsonpath_rw.jsonpath.Fields.reified_fields` | دالة |
| `جسونباث_رو_جسونباث_وهير` | `jsonpath_rw.jsonpath.Where` | دالة |
| `جسونباث_رو_جسونباث_وهير_جد` | `jsonpath_rw.jsonpath.Where.find` | دالة |
| `جسونباث_رو_جسونباث_ينتيرسيكت` | `jsonpath_rw.jsonpath.Intersect` | دالة |
| `جسونباث_رو_جسونباث_ينتيرسيكت_جد` | `jsonpath_rw.jsonpath.Intersect.find` | دالة |
| `جسونباث_رو_جسونباث_ينتيرسيكت_هل_سينجولار` | `jsonpath_rw.jsonpath.Intersect.is_singular` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير` | `jsonpath_rw.lexer.JsonPathLexer` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_ID` | `jsonpath_rw.lexer.JsonPathLexer.t_ID` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_باكوت` | `jsonpath_rw.lexer.JsonPathLexer.t_backquote` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_باكوت_خطأ` | `jsonpath_rw.lexer.JsonPathLexer.t_backquote_error` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_باكوت_كونتينت` | `jsonpath_rw.lexer.JsonPathLexer.t_backquote_content` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_باكوت_نهاية` | `jsonpath_rw.lexer.JsonPathLexer.t_backquote_end` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_باكوت_يسكاب` | `jsonpath_rw.lexer.JsonPathLexer.t_backquote_escape` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_خطأ` | `jsonpath_rw.lexer.JsonPathLexer.t_error` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت` | `jsonpath_rw.lexer.JsonPathLexer.t_doublequote` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_خطأ` | `jsonpath_rw.lexer.JsonPathLexer.t_doublequote_error` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_كونتينت` | `jsonpath_rw.lexer.JsonPathLexer.t_doublequote_content` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_نهاية` | `jsonpath_rw.lexer.JsonPathLexer.t_doublequote_end` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_داوبليكوت_يسكاب` | `jsonpath_rw.lexer.JsonPathLexer.t_doublequote_escape` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_رقم` | `jsonpath_rw.lexer.JsonPathLexer.t_NUMBER` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت` | `jsonpath_rw.lexer.JsonPathLexer.t_singlequote` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_خطأ` | `jsonpath_rw.lexer.JsonPathLexer.t_singlequote_error` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_كونتينت` | `jsonpath_rw.lexer.JsonPathLexer.t_singlequote_content` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_نهاية` | `jsonpath_rw.lexer.JsonPathLexer.t_singlequote_end` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_سينجليكوت_يسكاب` | `jsonpath_rw.lexer.JsonPathLexer.t_singlequote_escape` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_ت_نيولين` | `jsonpath_rw.lexer.JsonPathLexer.t_newline` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_توكينيز` | `jsonpath_rw.lexer.JsonPathLexer.tokenize` | دالة |
| `جسونباث_رو_ليكسير_جسون_مسار_ليكسير_خطأ` | `jsonpath_rw.lexer.JsonPathLexerError` | دالة |
