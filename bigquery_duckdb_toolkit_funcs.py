"""مولّد تلقائياً — مكتبة bigquery_duckdb_toolkit لـ APL.

مكتبة bigquery_duckdb_toolkit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bigquery_duckdb_toolkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIGQUERY_DUCKDB_TOOLKIT_FUNCS = {
    "بيجكويري_دوكدب_تولكيت_بيجكويري_إلى_بانداس_بيج_كويري_إلى_بانداس": "bigquery_duckdb_toolkit.bigquery_to_pandas.BigQueryToPandas",
    "بيجكويري_دوكدب_تولكيت_بيجكويري_إلى_بانداس_بيج_كويري_إلى_بانداس_جلب_قسّم_كولومن": "bigquery_duckdb_toolkit.bigquery_to_pandas.BigQueryToPandas.get_partition_column",
    "بيجكويري_دوكدب_تولكيت_بيجكويري_إلى_بانداس_بيج_كويري_إلى_بانداس_حمّل_بيجكويري_تابل": "bigquery_duckdb_toolkit.bigquery_to_pandas.BigQueryToPandas.load_bigquery_table",
    "بيجكويري_دوكدب_تولكيت_بيجكويري_إلى_بانداس_بيج_كويري_إلى_بانداس_صفّي_داتافرام": "bigquery_duckdb_toolkit.bigquery_to_pandas.BigQueryToPandas.filter_dataframe",
    "بيجكويري_دوكدب_تولكيت_بيجكويري_إلى_بانداس_بيج_كويري_إلى_بانداس_كونفيرت_بيانات_أنواع": "bigquery_duckdb_toolkit.bigquery_to_pandas.BigQueryToPandas.convert_data_types",
    "بيجكويري_دوكدب_تولكيت_بيجكويري_كلينت_بيج_كويري_كلينت": "bigquery_duckdb_toolkit.bigquery_client.BigQueryClient",
    "بيجكويري_دوكدب_تولكيت_بيجكويري_كلينت_بيج_كويري_كلينت_شغّل_كويري": "bigquery_duckdb_toolkit.bigquery_client.BigQueryClient.run_query",
    "بيجكويري_دوكدب_تولكيت_ينتيراكتيون_سيرفيك_ينتيراكتيون_سيرفيك": "bigquery_duckdb_toolkit.interaction_service.InteractionService",
    "بيجكويري_دوكدب_تولكيت_ينتيراكتيون_سيرفيك_ينتيراكتيون_سيرفيك_حمّل_بيانات_إلى_دوكدب": "bigquery_duckdb_toolkit.interaction_service.InteractionService.load_data_to_duckdb",
    "بيجكويري_دوكدب_تولكيت_ينتيراكتيون_سيرفيك_ينتيراكتيون_سيرفيك_ديسبلي_كويري_ريسولتس": "bigquery_duckdb_toolkit.interaction_service.InteractionService.display_query_results",
    "بيجكويري_دوكدب_تولكيت_ينتيراكتيون_سيرفيك_ينتيراكتيون_سيرفيك_شغّل_دوكدب_كويري": "bigquery_duckdb_toolkit.interaction_service.InteractionService.run_duckdb_query",
}

BIGQUERY_DUCKDB_TOOLKIT_CONSTS = {
}

IMPORT_MODULES = ['bigquery_duckdb_toolkit', 'bigquery_duckdb_toolkit.bigquery_client', 'bigquery_duckdb_toolkit.bigquery_to_pandas', 'bigquery_duckdb_toolkit.interaction_service']
IMPORT_CHECK = r"(?<![\w.])(?:bigquery_duckdb_toolkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIGQUERY_DUCKDB_TOOLKIT_HELP = [
    "# bigquery_duckdb_toolkit - مكتبة bigquery_duckdb_toolkit للغة APL",
]

_BIGQUERY_DUCKDB_TOOLKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bigquery_duckdb_toolkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BIGQUERY_DUCKDB_TOOLKIT_CONSTS:
        return BIGQUERY_DUCKDB_TOOLKIT_CONSTS[word]
    if word in BIGQUERY_DUCKDB_TOOLKIT_FUNCS:
        return BIGQUERY_DUCKDB_TOOLKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BIGQUERY_DUCKDB_TOOLKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BIGQUERY_DUCKDB_TOOLKIT_TOKEN.sub(_bigquery_duckdb_toolkit_replace, text)
