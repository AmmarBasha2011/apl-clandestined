"""مولّد تلقائياً — مكتبة clandestined لـ APL.

مكتبة clandestined للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clandestined، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLANDESTINED_FUNCS = {
    "كلانديستينيد_كلانديستينيد_رينديزفاوس_هاش": "clandestined.clandestined.RendezvousHash",
    "كلانديستينيد_كلانديستينيد_رينديزفاوس_هاش_أضف_نود": "clandestined.clandestined.RendezvousHash.add_node",
    "كلانديستينيد_كلانديستينيد_رينديزفاوس_هاش_احذف_نود": "clandestined.clandestined.RendezvousHash.remove_node",
    "كلانديستينيد_كلانديستينيد_رينديزفاوس_هاش_جد_نود": "clandestined.clandestined.RendezvousHash.find_node",
    "كلانديستينيد_كلانديستينيد_كلوستير": "clandestined.clandestined.Cluster",
    "كلانديستينيد_كلانديستينيد_كلوستير_أضف_زون": "clandestined.clandestined.Cluster.add_zone",
    "كلانديستينيد_كلانديستينيد_كلوستير_أضف_نود": "clandestined.clandestined.Cluster.add_node",
    "كلانديستينيد_كلانديستينيد_كلوستير_احذف_زون": "clandestined.clandestined.Cluster.remove_zone",
    "كلانديستينيد_كلانديستينيد_كلوستير_احذف_نود": "clandestined.clandestined.Cluster.remove_node",
    "كلانديستينيد_كلانديستينيد_كلوستير_جد_نوديس": "clandestined.clandestined.Cluster.find_nodes",
    "كلانديستينيد_كلانديستينيد_كلوستير_جد_نوديس_حسب_فهرس": "clandestined.clandestined.Cluster.find_nodes_by_index",
    "كلانديستينيد_كلانديستينيد_كلوستير_نود_اسم": "clandestined.clandestined.Cluster.node_name",
}

CLANDESTINED_CONSTS = {
    "كلانديستينيد_مورمور_3_مورمور3_IS_PYPY": "clandestined.murmur3.MURMUR3_IS_PYPY",
    "كلانديستينيد_مورمور_3_مورمور3_فالباك": "clandestined.murmur3.MURMUR3_FALLBACK",
}

IMPORT_MODULES = ['clandestined', 'clandestined.clandestined', 'clandestined.murmur3']
IMPORT_CHECK = r"(?<![\w.])(?:clandestined)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLANDESTINED_HELP = [
    "# clandestined - مكتبة clandestined للغة APL",
]

_CLANDESTINED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clandestined_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLANDESTINED_CONSTS:
        return CLANDESTINED_CONSTS[word]
    if word in CLANDESTINED_FUNCS:
        return CLANDESTINED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLANDESTINED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLANDESTINED_TOKEN.sub(_clandestined_replace, text)
