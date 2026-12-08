"""مولّد تلقائياً — مكتبة noflash_attention لـ APL.

مكتبة noflash_attention للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية noflash_attention، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOFLASH_ATTENTION_FUNCS = {
    "نوفلاش_اتينتيون_باتش_باتشيد_سدبا": "noflash_attention.patch.patched_sdpa",
    "نوفلاش_اتينتيون_باتش_ديسابل": "noflash_attention.patch.disable",
    "نوفلاش_اتينتيون_باتش_ف_9_باتشيد_سدبا": "noflash_attention.patch_v9.patched_sdpa",
    "نوفلاش_اتينتيون_باتش_ف_9_ديسابل": "noflash_attention.patch_v9.disable",
    "نوفلاش_اتينتيون_باتش_ف_9_مقطّع_سدبا": "noflash_attention.patch_v9.chunked_sdpa",
    "نوفلاش_اتينتيون_باتش_ف_9_مقطّع_سدبا_ينبلاك": "noflash_attention.patch_v9.chunked_sdpa_inplace",
    "نوفلاش_اتينتيون_باتش_ف_9_هل_ينابليد": "noflash_attention.patch_v9.is_enabled",
    "نوفلاش_اتينتيون_باتش_ف_9_ينابل": "noflash_attention.patch_v9.enable",
    "نوفلاش_اتينتيون_باتش_مقطّع_سدبا": "noflash_attention.patch.chunked_sdpa",
    "نوفلاش_اتينتيون_باتش_مقطّع_سدبا_ونلين": "noflash_attention.patch.chunked_sdpa_online",
    "نوفلاش_اتينتيون_باتش_مقطّع_سدبا_ينبلاك": "noflash_attention.patch.chunked_sdpa_inplace",
    "نوفلاش_اتينتيون_باتش_هل_ينابليد": "noflash_attention.patch.is_enabled",
    "نوفلاش_اتينتيون_باتش_ينابل": "noflash_attention.patch.enable",
    "نوفلاش_اتينتيون_ديتيكت_جبو_جلب_جبو_معلومات": "noflash_attention.detect_gpu.get_gpu_info",
    "نوفلاش_اتينتيون_ديتيكت_جبو_شاولد_فعّل": "noflash_attention.detect_gpu.should_activate",
    "نوفلاش_اتينتيون_فن_FFN_باتش_هاندل": "noflash_attention.ffn.FFNPatchHandle",
    "نوفلاش_اتينتيون_فن_FFN_باتش_هاندل_احذف": "noflash_attention.ffn.FFNPatchHandle.remove",
    "نوفلاش_اتينتيون_فن_باتش_فن": "noflash_attention.ffn.patch_ffn",
    "نوفلاش_اتينتيون_فن_مقطّع_FFN_غلاف": "noflash_attention.ffn.ChunkedFFNWrapper",
    "نوفلاش_اتينتيون_فن_مقطّع_FFN_غلاف_فوروارد": "noflash_attention.ffn.ChunkedFFNWrapper.forward",
}

NOFLASH_ATTENTION_CONSTS = {
    "نوفلاش_اتينتيون_FLASH_ثريشولد": "noflash_attention.FLASH_THRESHOLD",
    "نوفلاش_اتينتيون_باتش_FLASH_ثريشولد": "noflash_attention.patch.FLASH_THRESHOLD",
    "نوفلاش_اتينتيون_باتش_سوفتماكس_FTZ_ثريشولد": "noflash_attention.patch.SOFTMAX_FTZ_THRESHOLD",
    "نوفلاش_اتينتيون_باتش_ف_9_FLASH_ثريشولد": "noflash_attention.patch_v9.FLASH_THRESHOLD",
    "نوفلاش_اتينتيون_سوفتماكس_FTZ_ثريشولد": "noflash_attention.SOFTMAX_FTZ_THRESHOLD",
}

IMPORT_MODULES = ['noflash_attention', 'noflash_attention.detect_gpu', 'noflash_attention.ffn', 'noflash_attention.patch', 'noflash_attention.patch_v9']
IMPORT_CHECK = r"(?<![\w.])(?:noflash_attention)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOFLASH_ATTENTION_HELP = [
    "# noflash_attention - مكتبة noflash_attention للغة APL",
]

_NOFLASH_ATTENTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _noflash_attention_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOFLASH_ATTENTION_CONSTS:
        return NOFLASH_ATTENTION_CONSTS[word]
    if word in NOFLASH_ATTENTION_FUNCS:
        return NOFLASH_ATTENTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOFLASH_ATTENTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOFLASH_ATTENTION_TOKEN.sub(_noflash_attention_replace, text)
