Last updated: 2026-12-08

# مكتبة noflash_attention للغة APL

مكتبة noflash_attention للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `noflash_attention`.

## التثبيت

```
عمار مكتبة تحميل noflash_attention
```

أو من داخل مشروعك:

```apl
استورد noflash_attention
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `noflash_attention`، فلازم تكون متسطبة:

```
pip install noflash-attention
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 20، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نوفلاش_اتينتيون_باتش_باتشيد_سدبا` | `noflash_attention.patch.patched_sdpa` | دالة |
| `نوفلاش_اتينتيون_باتش_ديسابل` | `noflash_attention.patch.disable` | دالة |
| `نوفلاش_اتينتيون_باتش_ف_9_باتشيد_سدبا` | `noflash_attention.patch_v9.patched_sdpa` | دالة |
| `نوفلاش_اتينتيون_باتش_ف_9_ديسابل` | `noflash_attention.patch_v9.disable` | دالة |
| `نوفلاش_اتينتيون_باتش_ف_9_مقطّع_سدبا` | `noflash_attention.patch_v9.chunked_sdpa` | دالة |
| `نوفلاش_اتينتيون_باتش_ف_9_مقطّع_سدبا_ينبلاك` | `noflash_attention.patch_v9.chunked_sdpa_inplace` | دالة |
| `نوفلاش_اتينتيون_باتش_ف_9_هل_ينابليد` | `noflash_attention.patch_v9.is_enabled` | دالة |
| `نوفلاش_اتينتيون_باتش_ف_9_ينابل` | `noflash_attention.patch_v9.enable` | دالة |
| `نوفلاش_اتينتيون_باتش_مقطّع_سدبا` | `noflash_attention.patch.chunked_sdpa` | دالة |
| `نوفلاش_اتينتيون_باتش_مقطّع_سدبا_ونلين` | `noflash_attention.patch.chunked_sdpa_online` | دالة |
| `نوفلاش_اتينتيون_باتش_مقطّع_سدبا_ينبلاك` | `noflash_attention.patch.chunked_sdpa_inplace` | دالة |
| `نوفلاش_اتينتيون_باتش_هل_ينابليد` | `noflash_attention.patch.is_enabled` | دالة |
| `نوفلاش_اتينتيون_باتش_ينابل` | `noflash_attention.patch.enable` | دالة |
| `نوفلاش_اتينتيون_ديتيكت_جبو_جلب_جبو_معلومات` | `noflash_attention.detect_gpu.get_gpu_info` | دالة |
| `نوفلاش_اتينتيون_ديتيكت_جبو_شاولد_فعّل` | `noflash_attention.detect_gpu.should_activate` | دالة |
| `نوفلاش_اتينتيون_فن_FFN_باتش_هاندل` | `noflash_attention.ffn.FFNPatchHandle` | دالة |
| `نوفلاش_اتينتيون_فن_FFN_باتش_هاندل_احذف` | `noflash_attention.ffn.FFNPatchHandle.remove` | دالة |
| `نوفلاش_اتينتيون_فن_باتش_فن` | `noflash_attention.ffn.patch_ffn` | دالة |
| `نوفلاش_اتينتيون_فن_مقطّع_FFN_غلاف` | `noflash_attention.ffn.ChunkedFFNWrapper` | دالة |
| `نوفلاش_اتينتيون_فن_مقطّع_FFN_غلاف_فوروارد` | `noflash_attention.ffn.ChunkedFFNWrapper.forward` | دالة |
| `نوفلاش_اتينتيون_FLASH_ثريشولد` | `noflash_attention.FLASH_THRESHOLD` | ثابت |
| `نوفلاش_اتينتيون_باتش_FLASH_ثريشولد` | `noflash_attention.patch.FLASH_THRESHOLD` | ثابت |
| `نوفلاش_اتينتيون_باتش_سوفتماكس_FTZ_ثريشولد` | `noflash_attention.patch.SOFTMAX_FTZ_THRESHOLD` | ثابت |
| `نوفلاش_اتينتيون_باتش_ف_9_FLASH_ثريشولد` | `noflash_attention.patch_v9.FLASH_THRESHOLD` | ثابت |
| `نوفلاش_اتينتيون_سوفتماكس_FTZ_ثريشولد` | `noflash_attention.SOFTMAX_FTZ_THRESHOLD` | ثابت |
