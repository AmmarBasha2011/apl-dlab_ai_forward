"""مولّد تلقائياً — مكتبة dlab_ai_forward لـ APL.

مكتبة ai_forward للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ai_forward، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DLAB_AI_FORWARD_FUNCS = {
    "ي_فوروارد_تونيل_GPU_ميتريكس_كوليكتور": "ai_forward.tunnel.GPUMetricsCollector",
    "ي_فوروارد_تونيل_GPU_ميتريكس_كوليكتور_جلب_ميتريكس": "ai_forward.tunnel.GPUMetricsCollector.get_metrics",
    "ي_فوروارد_تونيل_تونيل_كلينت": "ai_forward.tunnel.TunnelClient",
    "ي_فوروارد_تونيل_تونيل_كلينت_إيقاف": "ai_forward.tunnel.TunnelClient.stop",
    "ي_فوروارد_تونيل_تونيل_كلينت_شغّل": "ai_forward.tunnel.TunnelClient.run",
}

DLAB_AI_FORWARD_CONSTS = {
    "ي_فوروارد_تونيل_بسوتيل_افيلابل": "ai_forward.tunnel.PSUTIL_AVAILABLE",
}

IMPORT_MODULES = ['ai_forward', 'ai_forward.tunnel']
IMPORT_CHECK = r"(?<![\w.])(?:ai_forward)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DLAB_AI_FORWARD_HELP = [
    "# dlab_ai_forward - مكتبة ai_forward للغة APL",
]

_DLAB_AI_FORWARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dlab_ai_forward_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DLAB_AI_FORWARD_CONSTS:
        return DLAB_AI_FORWARD_CONSTS[word]
    if word in DLAB_AI_FORWARD_FUNCS:
        return DLAB_AI_FORWARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DLAB_AI_FORWARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DLAB_AI_FORWARD_TOKEN.sub(_dlab_ai_forward_replace, text)
