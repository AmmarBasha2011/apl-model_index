"""مولّد تلقائياً — مكتبة model_index لـ APL.

مكتبة modelindex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية modelindex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MODEL_INDEX_FUNCS = {
    "موديلينديكس_حمّل_موديل_فهرس_حمّل": "modelindex.load_model_index.load",
    "موديلينديكس_حمّل_موديل_فهرس_حمّل_باسيد_عند_قاموس_فيلد_جويس": "modelindex.load_model_index.load_based_on_dict_field_guess",
    "موديلينديكس_حمّل_موديل_فهرس_يملك_عند_ليست_واحد_موديلس_مفتاح": "modelindex.load_model_index.has_at_least_one_models_key",
    "موديلينديكس_موديلس_أساس_موديل_فهرس_أساس_موديل_فهرس": "modelindex.models.BaseModelIndex.BaseModelIndex",
    "موديلينديكس_موديلس_أساس_موديل_فهرس_أساس_موديل_فهرس_تشيك": "modelindex.models.BaseModelIndex.BaseModelIndex.check",
    "موديلينديكس_موديلس_أساس_موديل_فهرس_أساس_موديل_فهرس_كوليكت_تشيك_يرورس": "modelindex.models.BaseModelIndex.BaseModelIndex.collect_check_errors",
    "موديلينديكس_موديلس_كوليكتيون_قائمة_كوليكتيون_قائمة": "modelindex.models.CollectionList.CollectionList",
    "موديلينديكس_موديلس_كوليكتيون_قائمة_كوليكتيون_قائمة_أضف": "modelindex.models.CollectionList.CollectionList.add",
    "موديلينديكس_موديلس_كوليكتيون_قائمة_كوليكتيون_قائمة_فروم_ملف": "modelindex.models.CollectionList.CollectionList.from_file",
    "موديلينديكس_موديلس_كوليكتيون_كوليكتيون": "modelindex.models.Collection.Collection",
    "موديلينديكس_موديلس_كوليكتيون_كوليكتيون_فروم_ملف": "modelindex.models.Collection.Collection.from_file",
    "موديلينديكس_موديلس_ليبراري_ليبراري": "modelindex.models.Library.Library",
    "موديلينديكس_موديلس_ليبراري_ليبراري_ريدم_كونتينت": "modelindex.models.Library.Library.readme_content",
    "موديلينديكس_موديلس_ليبراري_ليبراري_فروم_قاموس": "modelindex.models.Library.Library.from_dict",
    "موديلينديكس_موديلس_ليبراري_ليبراري_فروم_ملف": "modelindex.models.Library.Library.from_file",
    "موديلينديكس_موديلس_موديل_فهرس_موديل_فهرس": "modelindex.models.ModelIndex.ModelIndex",
    "موديلينديكس_موديلس_موديل_فهرس_موديل_فهرس_بويلد_موديلس_ويث_كوليكتيونس": "modelindex.models.ModelIndex.ModelIndex.build_models_with_collections",
    "موديلينديكس_موديلس_موديل_فهرس_موديل_فهرس_فروم_قاموس": "modelindex.models.ModelIndex.ModelIndex.from_dict",
    "موديلينديكس_موديلس_موديل_قائمة_موديل_قائمة": "modelindex.models.ModelList.ModelList",
    "موديلينديكس_موديلس_موديل_قائمة_موديل_قائمة_أضف": "modelindex.models.ModelList.ModelList.add",
    "موديلينديكس_موديلس_موديل_قائمة_موديل_قائمة_فروم_ملف": "modelindex.models.ModelList.ModelList.from_file",
    "موديلينديكس_موديلس_موديل_موديل": "modelindex.models.Model.Model",
    "موديلينديكس_موديلس_موديل_موديل_بويلد_فول_موديل": "modelindex.models.Model.Model.build_full_model",
    "موديلينديكس_موديلس_موديل_موديل_ريدم_كونتينت": "modelindex.models.Model.Model.readme_content",
    "موديلينديكس_موديلس_موديل_موديل_فروم_قاموس": "modelindex.models.Model.Model.from_dict",
    "موديلينديكس_موديلس_موديل_موديل_فروم_ملف": "modelindex.models.Model.Model.from_file",
    "موديلينديكس_موديلس_ميتاداتا_ميتاداتا": "modelindex.models.Metadata.Metadata",
    "موديلينديكس_موديلس_ميتاداتا_ميتاداتا_فروم_قاموس": "modelindex.models.Metadata.Metadata.from_dict",
    "موديلينديكس_موديلس_ميتاداتا_ميتاداتا_فروم_ملف": "modelindex.models.Metadata.Metadata.from_file",
    "موديلينديكس_موديلس_نتيجة_قائمة_نتيجة_قائمة": "modelindex.models.ResultList.ResultList",
    "موديلينديكس_موديلس_نتيجة_قائمة_نتيجة_قائمة_فروم_ملف": "modelindex.models.ResultList.ResultList.from_file",
    "موديلينديكس_موديلس_نتيجة_نتيجة": "modelindex.models.Result.Result",
    "موديلينديكس_موديلس_نتيجة_نتيجة_فروم_قاموس": "modelindex.models.Result.Result.from_dict",
    "موديلينديكس_موديلس_نتيجة_نتيجة_فروم_ملف": "modelindex.models.Result.Result.from_file",
    "موديلينديكس_وتيلس_حمّل_أي_فيليس_ويلدكارد": "modelindex.utils.load_any_files_wildcard",
    "موديلينديكس_وتيلس_حمّل_أي_ملف": "modelindex.utils.load_any_file",
    "موديلينديكس_وتيلس_حمّل_راو_فروم_ماركدون": "modelindex.utils.load_raw_from_markdown",
    "موديلينديكس_وتيلس_فول_فيليباث": "modelindex.utils.full_filepath",
    "موديلينديكس_وتيلس_كومينت_HTML_بارسير": "modelindex.utils.CommentHTMLParser",
    "موديلينديكس_وتيلس_كومينت_HTML_بارسير_هاندل_كومينت": "modelindex.utils.CommentHTMLParser.handle_comment",
    "موديلينديكس_وتيلس_لويركاس_مفاتيح": "modelindex.utils.lowercase_keys",
    "موديلينديكس_وتيلس_ميرج_ديكتس": "modelindex.utils.merge_dicts",
    "موديلينديكس_وتيلس_ميرج_ليستس_بيانات": "modelindex.utils.merge_lists_data",
    "موديلينديكس_وتيلس_يكسباند_ويلدكارد_مسار": "modelindex.utils.expand_wildcard_path",
}

MODEL_INDEX_CONSTS = {
    "موديلينديكس_حمّل_موديل_فهرس_MODEL_INDEX_ROOT_FILE": "modelindex.load_model_index.MODEL_INDEX_ROOT_FILE",
    "موديلينديكس_كونستس_MODEL_INDEX_ROOT_FILE": "modelindex.consts.MODEL_INDEX_ROOT_FILE",
}

IMPORT_MODULES = ['modelindex', 'modelindex.consts', 'modelindex.load_model_index', 'modelindex.models.BaseModelIndex', 'modelindex.models.Collection', 'modelindex.models.CollectionList', 'modelindex.models.Library', 'modelindex.models.Metadata', 'modelindex.models.Model', 'modelindex.models.ModelIndex', 'modelindex.models.ModelList', 'modelindex.models.Result', 'modelindex.models.ResultList', 'modelindex.utils', 'modelindex.version']
IMPORT_CHECK = r"(?<![\w.])(?:modelindex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MODEL_INDEX_HELP = [
    "# model_index - مكتبة modelindex للغة APL",
]

_MODEL_INDEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _model_index_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MODEL_INDEX_CONSTS:
        return MODEL_INDEX_CONSTS[word]
    if word in MODEL_INDEX_FUNCS:
        return MODEL_INDEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MODEL_INDEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MODEL_INDEX_TOKEN.sub(_model_index_replace, text)
