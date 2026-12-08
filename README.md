# مكتبة hikvision_nvr_downloader للغة APL

مكتبة hikvision_nvr_downloader للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hikvision_nvr_downloader`.

## التثبيت

```
عمار مكتبة تحميل hikvision_nvr_downloader
```

أو من داخل مشروعك:

```apl
استورد hikvision_nvr_downloader
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hikvision_nvr_downloader`، فلازم تكون متسطبة:

```
pip install hikvision-nvr-downloader
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 18، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هيكفيسيون_نفر_دونلودير_كونفيرت_بويلد_فمبيج_كوماند` | `hikvision_nvr_downloader.convert.build_ffmpeg_command` | دالة |
| `هيكفيسيون_نفر_دونلودير_كونفيرت_ثوانٍ_إلى_همس` | `hikvision_nvr_downloader.convert.seconds_to_hms` | دالة |
| `هيكفيسيون_نفر_دونلودير_كونفيرت_جلب_اوديو_كوديك` | `hikvision_nvr_downloader.convert.get_audio_codec` | دالة |
| `هيكفيسيون_نفر_دونلودير_كونفيرت_جلب_فيديو_دوراتيون` | `hikvision_nvr_downloader.convert.get_video_duration` | دالة |
| `هيكفيسيون_نفر_دونلودير_كونفيرت_جلب_فيديو_كوديك` | `hikvision_nvr_downloader.convert.get_video_codec` | دالة |
| `هيكفيسيون_نفر_دونلودير_كونفيرت_جلب_ميديا_معلومات` | `hikvision_nvr_downloader.convert.get_media_info` | دالة |
| `هيكفيسيون_نفر_دونلودير_كونفيرت_كونفيرت_اند_تريم` | `hikvision_nvr_downloader.convert.convertAndTrim` | دالة |
| `هيكفيسيون_نفر_دونلودير_كونفيرت_ميديا_معلومات` | `hikvision_nvr_downloader.convert.MediaInfo` | دالة |
| `هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_تدفق_نوع` | `hikvision_nvr_downloader.hikvision_nvr_downloader.StreamType` | دالة |
| `هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_تدفق_نوع_إلى_تراك_يد` | `hikvision_nvr_downloader.hikvision_nvr_downloader.StreamType.to_track_id` | دالة |
| `هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_سيرتش_طابق` | `hikvision_nvr_downloader.hikvision_nvr_downloader.SearchMatch` | دالة |
| `هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_هيكفيسيون_NVR_كلينت` | `hikvision_nvr_downloader.hikvision_nvr_downloader.HikvisionNVRClient` | دالة |
| `هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_هيكفيسيون_NVR_كلينت_جينيرات_ميتا_بيانات` | `hikvision_nvr_downloader.hikvision_nvr_downloader.HikvisionNVRClient.generate_meta_data` | دالة |
| `هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_هيكفيسيون_NVR_كلينت_دونلود_حسب_وقت` | `hikvision_nvr_downloader.hikvision_nvr_downloader.HikvisionNVRClient.download_by_time` | دالة |
| `هيكفيسيون_نفر_دونلودير_وتيلس_تشيك_فري_سباك` | `hikvision_nvr_downloader.utils.check_free_space` | دالة |
| `هيكفيسيون_نفر_دونلودير_وتيلس_جلب_تريمينج_بارامس` | `hikvision_nvr_downloader.utils.get_trimming_params` | دالة |
| `هيكفيسيون_نفر_دونلودير_وتيلس_جلب_كويري_بارام_فروم_بليباك_وري` | `hikvision_nvr_downloader.utils.getQueryParamFromPlaybackUri` | دالة |
| `هيكفيسيون_نفر_دونلودير_وتيلس_كونفيرت_وتك_إلى_لوكال_فور_هيكفيسيون` | `hikvision_nvr_downloader.utils.convert_utc_to_local_for_hikvision` | دالة |
| `هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_تدفق_نوع_MAIN` | `hikvision_nvr_downloader.hikvision_nvr_downloader.StreamType.MAIN` | ثابت |
| `هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_تدفق_نوع_SUB` | `hikvision_nvr_downloader.hikvision_nvr_downloader.StreamType.SUB` | ثابت |
