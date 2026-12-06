"""مولّد تلقائياً — مكتبة accumulation_tree لـ APL.

مكتبة accumulation_tree للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية accumulation_tree، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACCUMULATION_TREE_FUNCS = {
    "اكومولاتيون_تري_ابكتري_PYPY_ABC_تري": "accumulation_tree.abctree.PYPY_ABCTree",
    "اكومولاتيون_تري_ابكتري_PYPY_ABC_تري_تكرار_عناصر": "accumulation_tree.abctree.PYPY_ABCTree.iter_items",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري": "accumulation_tree.abctree.CPYTHON_ABCTree",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_أدنى_عنصر": "accumulation_tree.abctree.CPYTHON_ABCTree.min_item",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_أقصى_عنصر": "accumulation_tree.abctree.CPYTHON_ABCTree.max_item",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_اسحب_عنصر": "accumulation_tree.abctree.CPYTHON_ABCTree.pop_item",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_اسحب_عنصراً": "accumulation_tree.abctree.CPYTHON_ABCTree.popitem",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_امسح": "accumulation_tree.abctree.CPYTHON_ABCTree.clear",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_بريف_عنصر": "accumulation_tree.abctree.CPYTHON_ABCTree.prev_item",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_تكرار_عناصر": "accumulation_tree.abctree.CPYTHON_ABCTree.iter_items",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_جلب_قيمة": "accumulation_tree.abctree.CPYTHON_ABCTree.get_value",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_سوك_عنصر": "accumulation_tree.abctree.CPYTHON_ABCTree.succ_item",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_سيلينج_عنصر": "accumulation_tree.abctree.CPYTHON_ABCTree.ceiling_item",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_فلور_عنصر": "accumulation_tree.abctree.CPYTHON_ABCTree.floor_item",
    "اكومولاتيون_تري_ابكتري_كبيثون_ABC_تري_فوريتش": "accumulation_tree.abctree.CPYTHON_ABCTree.foreach",
    "اكومولاتيون_تري_اكومولاتيون_تري_RB_تري": "accumulation_tree.accumulation_tree.RBTree",
    "اكومولاتيون_تري_اكومولاتيون_تري_اكومولاتيون_تري": "accumulation_tree.accumulation_tree.AccumulationTree",
    "اكومولاتيون_تري_اكومولاتيون_تري_نود": "accumulation_tree.accumulation_tree.Node",
    "اكومولاتيون_تري_اكومولاتيون_تري_نود_فري": "accumulation_tree.accumulation_tree.Node.free",
    "اكومولاتيون_تري_اكومولاتيون_تري_نول_مفتاح": "accumulation_tree.accumulation_tree.NullKey",
    "اكومولاتيون_تري_تريسليك_تري_شريحة": "accumulation_tree.treeslice.TreeSlice",
    "اكومولاتيون_تري_تريسليك_تري_شريحة_عناصر": "accumulation_tree.treeslice.TreeSlice.items",
    "اكومولاتيون_تري_تريسليك_تري_شريحة_قيم": "accumulation_tree.treeslice.TreeSlice.values",
    "اكومولاتيون_تري_تريسليك_تري_شريحة_مفاتيح": "accumulation_tree.treeslice.TreeSlice.keys",
}

ACCUMULATION_TREE_CONSTS = {
    "اكومولاتيون_تري_ابكتري_PYPY": "accumulation_tree.abctree.PYPY",
}

IMPORT_MODULES = ['accumulation_tree', 'accumulation_tree.abctree', 'accumulation_tree.accumulation_tree', 'accumulation_tree.treeslice']
IMPORT_CHECK = r"(?<![\w.])(?:accumulation_tree)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACCUMULATION_TREE_HELP = [
    "# accumulation_tree - مكتبة accumulation_tree للغة APL",
]

_ACCUMULATION_TREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _accumulation_tree_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACCUMULATION_TREE_CONSTS:
        return ACCUMULATION_TREE_CONSTS[word]
    if word in ACCUMULATION_TREE_FUNCS:
        return ACCUMULATION_TREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACCUMULATION_TREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACCUMULATION_TREE_TOKEN.sub(_accumulation_tree_replace, text)
