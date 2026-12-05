"""مولّد تلقائياً — مكتبة antsibull_docs_parser لـ APL.

مكتبة antsibull_docs_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية antsibull_docs_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANTSIBULL_DOCS_PARSER_FUNCS = {
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_إلى_انسيبل_دوك_نص": "antsibull_docs_parser.ansible_doc_text.to_ansible_doc_text",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_بلوجين": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_plugin",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_بولد": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_bold",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_خطأ": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_error",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_خيار_اسم": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_option_name",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_خيار_قيمة": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_option_value",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_رست_ريف": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_rst_ref",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_ريتورن_قيمة": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_return_value",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_كود": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_code",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_لينك": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_link",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_مودول": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_module",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_نص": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_text",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_هوريزونتال_سطر": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_horizontal_line",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_ورل": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_url",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_يتاليك": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_italic",
    "انتسيبول_دوكس_بارسير_انسيبل_دوك_نص_انسيبل_دوك_نص_فورماتير_فورمات_ينف_فاريابل": "antsibull_docs_parser.ansible_doc_text.AnsibleDocTextFormatter.format_env_variable",
    "انتسيبول_دوكس_بارسير_بارسير_بارس": "antsibull_docs_parser.parser.parse",
    "انتسيبول_دوكس_بارسير_بارسير_بارسير": "antsibull_docs_parser.parser.Parser",
    "انتسيبول_دوكس_بارسير_بارسير_بارسير_بارس_نص": "antsibull_docs_parser.parser.Parser.parse_string",
    "انتسيبول_دوكس_بارسير_بارسير_كوماند_بارسير": "antsibull_docs_parser.parser.CommandParser",
    "انتسيبول_دوكس_بارسير_بارسير_كوماند_بارسير_بارس": "antsibull_docs_parser.parser.CommandParser.parse",
    "انتسيبول_دوكس_بارسير_بارسير_كوماند_بارسير_يكس": "antsibull_docs_parser.parser.CommandParserEx",
    "انتسيبول_دوكس_بارسير_بارسير_كونتيكست": "antsibull_docs_parser.parser.Context",
    "انتسيبول_دوكس_بارسير_بارسير_وهيتيسباك": "antsibull_docs_parser.parser.Whitespace",
    "انتسيبول_دوكس_بارسير_دوم_RST_ريف_جزء": "antsibull_docs_parser.dom.RSTRefPart",
    "انتسيبول_دوكس_بارسير_دوم_URL_جزء": "antsibull_docs_parser.dom.URLPart",
    "انتسيبول_دوكس_بارسير_دوم_بلوجين_جزء": "antsibull_docs_parser.dom.PluginPart",
    "انتسيبول_دوكس_بارسير_دوم_بلوجين_يدينتيفير": "antsibull_docs_parser.dom.PluginIdentifier",
    "انتسيبول_دوكس_بارسير_دوم_بولد_جزء": "antsibull_docs_parser.dom.BoldPart",
    "انتسيبول_دوكس_بارسير_دوم_جزء_نوع": "antsibull_docs_parser.dom.PartType",
    "انتسيبول_دوكس_بارسير_دوم_خطأ_جزء": "antsibull_docs_parser.dom.ErrorPart",
    "انتسيبول_دوكس_بارسير_دوم_خيار_اسم_جزء": "antsibull_docs_parser.dom.OptionNamePart",
    "انتسيبول_دوكس_بارسير_دوم_خيار_قيمة_جزء": "antsibull_docs_parser.dom.OptionValuePart",
    "انتسيبول_دوكس_بارسير_دوم_ريتورن_قيمة_جزء": "antsibull_docs_parser.dom.ReturnValuePart",
    "انتسيبول_دوكس_بارسير_دوم_كود_جزء": "antsibull_docs_parser.dom.CodePart",
    "انتسيبول_دوكس_بارسير_دوم_لينك_جزء": "antsibull_docs_parser.dom.LinkPart",
    "انتسيبول_دوكس_بارسير_دوم_مودول_جزء": "antsibull_docs_parser.dom.ModulePart",
    "انتسيبول_دوكس_بارسير_دوم_نص_جزء": "antsibull_docs_parser.dom.TextPart",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير": "antsibull_docs_parser.dom.NoopWalker",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_بلوجين": "antsibull_docs_parser.dom.NoopWalker.process_plugin",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_بولد": "antsibull_docs_parser.dom.NoopWalker.process_bold",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_خطأ": "antsibull_docs_parser.dom.NoopWalker.process_error",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_خيار_اسم": "antsibull_docs_parser.dom.NoopWalker.process_option_name",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_خيار_قيمة": "antsibull_docs_parser.dom.NoopWalker.process_option_value",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_رست_ريف": "antsibull_docs_parser.dom.NoopWalker.process_rst_ref",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_ريتورن_قيمة": "antsibull_docs_parser.dom.NoopWalker.process_return_value",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_كود": "antsibull_docs_parser.dom.NoopWalker.process_code",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_لينك": "antsibull_docs_parser.dom.NoopWalker.process_link",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_مودول": "antsibull_docs_parser.dom.NoopWalker.process_module",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_نص": "antsibull_docs_parser.dom.NoopWalker.process_text",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_هوريزونتال_سطر": "antsibull_docs_parser.dom.NoopWalker.process_horizontal_line",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_ورل": "antsibull_docs_parser.dom.NoopWalker.process_url",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_يتاليك": "antsibull_docs_parser.dom.NoopWalker.process_italic",
    "انتسيبول_دوكس_بارسير_دوم_نوب_والكير_بروسيس_ينف_فاريابل": "antsibull_docs_parser.dom.NoopWalker.process_env_variable",
    "انتسيبول_دوكس_بارسير_دوم_هوريزونتال_سطر_جزء": "antsibull_docs_parser.dom.HorizontalLinePart",
    "انتسيبول_دوكس_بارسير_دوم_والك": "antsibull_docs_parser.dom.walk",
    "انتسيبول_دوكس_بارسير_دوم_والكير": "antsibull_docs_parser.dom.Walker",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_بلوجين": "antsibull_docs_parser.dom.Walker.process_plugin",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_بولد": "antsibull_docs_parser.dom.Walker.process_bold",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_خطأ": "antsibull_docs_parser.dom.Walker.process_error",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_خيار_اسم": "antsibull_docs_parser.dom.Walker.process_option_name",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_خيار_قيمة": "antsibull_docs_parser.dom.Walker.process_option_value",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_رست_ريف": "antsibull_docs_parser.dom.Walker.process_rst_ref",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_ريتورن_قيمة": "antsibull_docs_parser.dom.Walker.process_return_value",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_كود": "antsibull_docs_parser.dom.Walker.process_code",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_لينك": "antsibull_docs_parser.dom.Walker.process_link",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_مودول": "antsibull_docs_parser.dom.Walker.process_module",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_نص": "antsibull_docs_parser.dom.Walker.process_text",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_هوريزونتال_سطر": "antsibull_docs_parser.dom.Walker.process_horizontal_line",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_ورل": "antsibull_docs_parser.dom.Walker.process_url",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_يتاليك": "antsibull_docs_parser.dom.Walker.process_italic",
    "انتسيبول_دوكس_بارسير_دوم_والكير_بروسيس_ينف_فاريابل": "antsibull_docs_parser.dom.Walker.process_env_variable",
    "انتسيبول_دوكس_بارسير_دوم_يتاليك_جزء": "antsibull_docs_parser.dom.ItalicPart",
    "انتسيبول_دوكس_بارسير_دوم_ينف_فاريابل_جزء": "antsibull_docs_parser.dom.EnvVariablePart",
    "انتسيبول_دوكس_بارسير_رست_إلى_رست": "antsibull_docs_parser.rst.to_rst",
    "انتسيبول_دوكس_بارسير_رست_إلى_رست_بلين": "antsibull_docs_parser.rst.to_rst_plain",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير": "antsibull_docs_parser.rst.AntsibullRSTFormatter",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_بلوجين": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_plugin",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_بولد": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_bold",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_خطأ": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_error",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_خيار_اسم": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_option_name",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_خيار_قيمة": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_option_value",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_رست_ريف": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_rst_ref",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_ريتورن_قيمة": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_return_value",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_كود": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_code",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_لينك": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_link",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_مودول": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_module",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_نص": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_text",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_هوريزونتال_سطر": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_horizontal_line",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_ورل": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_url",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_يتاليك": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_italic",
    "انتسيبول_دوكس_بارسير_رست_انتسيبول_RST_فورماتير_فورمات_ينف_فاريابل": "antsibull_docs_parser.rst.AntsibullRSTFormatter.format_env_variable",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير": "antsibull_docs_parser.rst.PlainRSTFormatter",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_بلوجين": "antsibull_docs_parser.rst.PlainRSTFormatter.format_plugin",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_بولد": "antsibull_docs_parser.rst.PlainRSTFormatter.format_bold",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_خطأ": "antsibull_docs_parser.rst.PlainRSTFormatter.format_error",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_خيار_اسم": "antsibull_docs_parser.rst.PlainRSTFormatter.format_option_name",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_خيار_قيمة": "antsibull_docs_parser.rst.PlainRSTFormatter.format_option_value",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_رست_ريف": "antsibull_docs_parser.rst.PlainRSTFormatter.format_rst_ref",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_ريتورن_قيمة": "antsibull_docs_parser.rst.PlainRSTFormatter.format_return_value",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_كود": "antsibull_docs_parser.rst.PlainRSTFormatter.format_code",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_لينك": "antsibull_docs_parser.rst.PlainRSTFormatter.format_link",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_مودول": "antsibull_docs_parser.rst.PlainRSTFormatter.format_module",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_نص": "antsibull_docs_parser.rst.PlainRSTFormatter.format_text",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_هوريزونتال_سطر": "antsibull_docs_parser.rst.PlainRSTFormatter.format_horizontal_line",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_ورل": "antsibull_docs_parser.rst.PlainRSTFormatter.format_url",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_يتاليك": "antsibull_docs_parser.rst.PlainRSTFormatter.format_italic",
    "انتسيبول_دوكس_بارسير_رست_بلين_RST_فورماتير_فورمات_ينف_فاريابل": "antsibull_docs_parser.rst.PlainRSTFormatter.format_env_variable",
    "انتسيبول_دوكس_بارسير_رست_بوستبروسيس_رست_باراجراف": "antsibull_docs_parser.rst.postprocess_rst_paragraph",
    "انتسيبول_دوكس_بارسير_رست_رست_يسكاب": "antsibull_docs_parser.rst.rst_escape",
    "انتسيبول_دوكس_بارسير_فورمات_فورمات_باراجرافس": "antsibull_docs_parser.format.format_paragraphs",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير": "antsibull_docs_parser.format.Formatter",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_بلوجين": "antsibull_docs_parser.format.Formatter.format_plugin",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_بولد": "antsibull_docs_parser.format.Formatter.format_bold",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_خطأ": "antsibull_docs_parser.format.Formatter.format_error",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_خيار_اسم": "antsibull_docs_parser.format.Formatter.format_option_name",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_خيار_قيمة": "antsibull_docs_parser.format.Formatter.format_option_value",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_رست_ريف": "antsibull_docs_parser.format.Formatter.format_rst_ref",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_ريتورن_قيمة": "antsibull_docs_parser.format.Formatter.format_return_value",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_كود": "antsibull_docs_parser.format.Formatter.format_code",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_لينك": "antsibull_docs_parser.format.Formatter.format_link",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_مودول": "antsibull_docs_parser.format.Formatter.format_module",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_نص": "antsibull_docs_parser.format.Formatter.format_text",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_هوريزونتال_سطر": "antsibull_docs_parser.format.Formatter.format_horizontal_line",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_ورل": "antsibull_docs_parser.format.Formatter.format_url",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_يتاليك": "antsibull_docs_parser.format.Formatter.format_italic",
    "انتسيبول_دوكس_بارسير_فورمات_فورماتير_فورمات_ينف_فاريابل": "antsibull_docs_parser.format.Formatter.format_env_variable",
    "انتسيبول_دوكس_بارسير_فورمات_لينك_بروفيدير": "antsibull_docs_parser.format.LinkProvider",
    "انتسيبول_دوكس_بارسير_فورمات_لينك_بروفيدير_بلوجين_خيار_ليك_لينك": "antsibull_docs_parser.format.LinkProvider.plugin_option_like_link",
    "انتسيبول_دوكس_بارسير_فورمات_لينك_بروفيدير_بلوجين_لينك": "antsibull_docs_parser.format.LinkProvider.plugin_link",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير": "antsibull_docs_parser.md.MDFormatter",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_بلوجين": "antsibull_docs_parser.md.MDFormatter.format_plugin",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_بولد": "antsibull_docs_parser.md.MDFormatter.format_bold",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_خطأ": "antsibull_docs_parser.md.MDFormatter.format_error",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_خيار_اسم": "antsibull_docs_parser.md.MDFormatter.format_option_name",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_خيار_قيمة": "antsibull_docs_parser.md.MDFormatter.format_option_value",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_رست_ريف": "antsibull_docs_parser.md.MDFormatter.format_rst_ref",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_ريتورن_قيمة": "antsibull_docs_parser.md.MDFormatter.format_return_value",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_كود": "antsibull_docs_parser.md.MDFormatter.format_code",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_لينك": "antsibull_docs_parser.md.MDFormatter.format_link",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_مودول": "antsibull_docs_parser.md.MDFormatter.format_module",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_نص": "antsibull_docs_parser.md.MDFormatter.format_text",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_هوريزونتال_سطر": "antsibull_docs_parser.md.MDFormatter.format_horizontal_line",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_ورل": "antsibull_docs_parser.md.MDFormatter.format_url",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_يتاليك": "antsibull_docs_parser.md.MDFormatter.format_italic",
    "انتسيبول_دوكس_بارسير_مد_MD_فورماتير_فورمات_ينف_فاريابل": "antsibull_docs_parser.md.MDFormatter.format_env_variable",
    "انتسيبول_دوكس_بارسير_مد_إلى_مد": "antsibull_docs_parser.md.to_md",
    "انتسيبول_دوكس_بارسير_مد_بوستبروسيس_مد_باراجراف": "antsibull_docs_parser.md.postprocess_md_paragraph",
    "انتسيبول_دوكس_بارسير_مد_مد_يسكاب": "antsibull_docs_parser.md.md_escape",
    "انتسيبول_دوكس_بارسير_هتمل_إلى_هتمل": "antsibull_docs_parser.html.to_html",
    "انتسيبول_دوكس_بارسير_هتمل_إلى_هتمل_بلين": "antsibull_docs_parser.html.to_html_plain",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير": "antsibull_docs_parser.html.AntsibullHTMLFormatter",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_بلوجين": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_plugin",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_بولد": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_bold",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_خطأ": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_error",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_خيار_اسم": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_option_name",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_خيار_قيمة": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_option_value",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_رست_ريف": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_rst_ref",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_ريتورن_قيمة": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_return_value",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_كود": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_code",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_لينك": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_link",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_مودول": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_module",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_نص": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_text",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_هوريزونتال_سطر": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_horizontal_line",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_ورل": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_url",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_يتاليك": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_italic",
    "انتسيبول_دوكس_بارسير_هتمل_انتسيبول_HTML_فورماتير_فورمات_ينف_فاريابل": "antsibull_docs_parser.html.AntsibullHTMLFormatter.format_env_variable",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير": "antsibull_docs_parser.html.PlainHTMLFormatter",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_بلوجين": "antsibull_docs_parser.html.PlainHTMLFormatter.format_plugin",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_بولد": "antsibull_docs_parser.html.PlainHTMLFormatter.format_bold",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_خطأ": "antsibull_docs_parser.html.PlainHTMLFormatter.format_error",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_خيار_اسم": "antsibull_docs_parser.html.PlainHTMLFormatter.format_option_name",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_خيار_قيمة": "antsibull_docs_parser.html.PlainHTMLFormatter.format_option_value",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_رست_ريف": "antsibull_docs_parser.html.PlainHTMLFormatter.format_rst_ref",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_ريتورن_قيمة": "antsibull_docs_parser.html.PlainHTMLFormatter.format_return_value",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_كود": "antsibull_docs_parser.html.PlainHTMLFormatter.format_code",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_لينك": "antsibull_docs_parser.html.PlainHTMLFormatter.format_link",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_مودول": "antsibull_docs_parser.html.PlainHTMLFormatter.format_module",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_نص": "antsibull_docs_parser.html.PlainHTMLFormatter.format_text",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_هوريزونتال_سطر": "antsibull_docs_parser.html.PlainHTMLFormatter.format_horizontal_line",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_ورل": "antsibull_docs_parser.html.PlainHTMLFormatter.format_url",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_يتاليك": "antsibull_docs_parser.html.PlainHTMLFormatter.format_italic",
    "انتسيبول_دوكس_بارسير_هتمل_بلين_HTML_فورماتير_فورمات_ينف_فاريابل": "antsibull_docs_parser.html.PlainHTMLFormatter.format_env_variable",
    "انتسيبول_دوكس_بارسير_هتمل_هتمل_يسكاب": "antsibull_docs_parser.html.html_escape",
}

ANTSIBULL_DOCS_PARSER_CONSTS = {
}

IMPORT_MODULES = ['antsibull_docs_parser', 'antsibull_docs_parser.ansible_doc_text', 'antsibull_docs_parser.dom', 'antsibull_docs_parser.format', 'antsibull_docs_parser.html', 'antsibull_docs_parser.md', 'antsibull_docs_parser.parser', 'antsibull_docs_parser.rst']
IMPORT_CHECK = r"(?<![\w.])(?:antsibull_docs_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANTSIBULL_DOCS_PARSER_HELP = [
    "# antsibull_docs_parser - مكتبة antsibull_docs_parser للغة APL",
]

_ANTSIBULL_DOCS_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _antsibull_docs_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANTSIBULL_DOCS_PARSER_CONSTS:
        return ANTSIBULL_DOCS_PARSER_CONSTS[word]
    if word in ANTSIBULL_DOCS_PARSER_FUNCS:
        return ANTSIBULL_DOCS_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANTSIBULL_DOCS_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANTSIBULL_DOCS_PARSER_TOKEN.sub(_antsibull_docs_parser_replace, text)
