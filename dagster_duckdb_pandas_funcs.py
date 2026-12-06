"""مولّد تلقائياً — مكتبة dagster_duckdb_pandas لـ APL.

مكتبة dagster_duckdb_pandas للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dagster_duckdb_pandas، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DAGSTER_DUCKDB_PANDAS_FUNCS = {
    "داجستير_دوكدب_بانداس_دوكدب_بانداس_نوع_هاندلير_دوك_DB_بانداس_IO_ماناجير": "dagster_duckdb_pandas.duckdb_pandas_type_handler.DuckDBPandasIOManager",
    "داجستير_دوكدب_بانداس_دوكدب_بانداس_نوع_هاندلير_دوك_DB_بانداس_IO_ماناجير_افتراضي_حمّل_نوع": "dagster_duckdb_pandas.duckdb_pandas_type_handler.DuckDBPandasIOManager.default_load_type",
    "داجستير_دوكدب_بانداس_دوكدب_بانداس_نوع_هاندلير_دوك_DB_بانداس_IO_ماناجير_نوع_هاندليرس": "dagster_duckdb_pandas.duckdb_pandas_type_handler.DuckDBPandasIOManager.type_handlers",
    "داجستير_دوكدب_بانداس_دوكدب_بانداس_نوع_هاندلير_دوك_DB_بانداس_نوع_هاندلير": "dagster_duckdb_pandas.duckdb_pandas_type_handler.DuckDBPandasTypeHandler",
    "داجستير_دوكدب_بانداس_دوكدب_بانداس_نوع_هاندلير_دوك_DB_بانداس_نوع_هاندلير_حمّل_ينبوت": "dagster_duckdb_pandas.duckdb_pandas_type_handler.DuckDBPandasTypeHandler.load_input",
    "داجستير_دوكدب_بانداس_دوكدب_بانداس_نوع_هاندلير_دوك_DB_بانداس_نوع_هاندلير_هاندل_اوتبوت": "dagster_duckdb_pandas.duckdb_pandas_type_handler.DuckDBPandasTypeHandler.handle_output",
}

DAGSTER_DUCKDB_PANDAS_CONSTS = {
}

IMPORT_MODULES = ['dagster_duckdb_pandas', 'dagster_duckdb_pandas.duckdb_pandas_type_handler']
IMPORT_CHECK = r"(?<![\w.])(?:dagster_duckdb_pandas)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DAGSTER_DUCKDB_PANDAS_HELP = [
    "# dagster_duckdb_pandas - مكتبة dagster_duckdb_pandas للغة APL",
]

_DAGSTER_DUCKDB_PANDAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dagster_duckdb_pandas_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DAGSTER_DUCKDB_PANDAS_CONSTS:
        return DAGSTER_DUCKDB_PANDAS_CONSTS[word]
    if word in DAGSTER_DUCKDB_PANDAS_FUNCS:
        return DAGSTER_DUCKDB_PANDAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DAGSTER_DUCKDB_PANDAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DAGSTER_DUCKDB_PANDAS_TOKEN.sub(_dagster_duckdb_pandas_replace, text)
