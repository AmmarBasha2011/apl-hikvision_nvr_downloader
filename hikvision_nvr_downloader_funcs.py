"""مولّد تلقائياً — مكتبة hikvision_nvr_downloader لـ APL.

مكتبة hikvision_nvr_downloader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hikvision_nvr_downloader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIKVISION_NVR_DOWNLOADER_FUNCS = {
    "هيكفيسيون_نفر_دونلودير_كونفيرت_بويلد_فمبيج_كوماند": "hikvision_nvr_downloader.convert.build_ffmpeg_command",
    "هيكفيسيون_نفر_دونلودير_كونفيرت_ثوانٍ_إلى_همس": "hikvision_nvr_downloader.convert.seconds_to_hms",
    "هيكفيسيون_نفر_دونلودير_كونفيرت_جلب_اوديو_كوديك": "hikvision_nvr_downloader.convert.get_audio_codec",
    "هيكفيسيون_نفر_دونلودير_كونفيرت_جلب_فيديو_دوراتيون": "hikvision_nvr_downloader.convert.get_video_duration",
    "هيكفيسيون_نفر_دونلودير_كونفيرت_جلب_فيديو_كوديك": "hikvision_nvr_downloader.convert.get_video_codec",
    "هيكفيسيون_نفر_دونلودير_كونفيرت_جلب_ميديا_معلومات": "hikvision_nvr_downloader.convert.get_media_info",
    "هيكفيسيون_نفر_دونلودير_كونفيرت_كونفيرت_اند_تريم": "hikvision_nvr_downloader.convert.convertAndTrim",
    "هيكفيسيون_نفر_دونلودير_كونفيرت_ميديا_معلومات": "hikvision_nvr_downloader.convert.MediaInfo",
    "هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_تدفق_نوع": "hikvision_nvr_downloader.hikvision_nvr_downloader.StreamType",
    "هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_تدفق_نوع_إلى_تراك_يد": "hikvision_nvr_downloader.hikvision_nvr_downloader.StreamType.to_track_id",
    "هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_سيرتش_طابق": "hikvision_nvr_downloader.hikvision_nvr_downloader.SearchMatch",
    "هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_هيكفيسيون_NVR_كلينت": "hikvision_nvr_downloader.hikvision_nvr_downloader.HikvisionNVRClient",
    "هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_هيكفيسيون_NVR_كلينت_جينيرات_ميتا_بيانات": "hikvision_nvr_downloader.hikvision_nvr_downloader.HikvisionNVRClient.generate_meta_data",
    "هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_هيكفيسيون_NVR_كلينت_دونلود_حسب_وقت": "hikvision_nvr_downloader.hikvision_nvr_downloader.HikvisionNVRClient.download_by_time",
    "هيكفيسيون_نفر_دونلودير_وتيلس_تشيك_فري_سباك": "hikvision_nvr_downloader.utils.check_free_space",
    "هيكفيسيون_نفر_دونلودير_وتيلس_جلب_تريمينج_بارامس": "hikvision_nvr_downloader.utils.get_trimming_params",
    "هيكفيسيون_نفر_دونلودير_وتيلس_جلب_كويري_بارام_فروم_بليباك_وري": "hikvision_nvr_downloader.utils.getQueryParamFromPlaybackUri",
    "هيكفيسيون_نفر_دونلودير_وتيلس_كونفيرت_وتك_إلى_لوكال_فور_هيكفيسيون": "hikvision_nvr_downloader.utils.convert_utc_to_local_for_hikvision",
}

HIKVISION_NVR_DOWNLOADER_CONSTS = {
    "هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_تدفق_نوع_MAIN": "hikvision_nvr_downloader.hikvision_nvr_downloader.StreamType.MAIN",
    "هيكفيسيون_نفر_دونلودير_هيكفيسيون_نفر_دونلودير_تدفق_نوع_SUB": "hikvision_nvr_downloader.hikvision_nvr_downloader.StreamType.SUB",
}

IMPORT_MODULES = ['hikvision_nvr_downloader', 'hikvision_nvr_downloader.convert', 'hikvision_nvr_downloader.hikvision_nvr_downloader', 'hikvision_nvr_downloader.utils']
IMPORT_CHECK = r"(?<![\w.])(?:hikvision_nvr_downloader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIKVISION_NVR_DOWNLOADER_HELP = [
    "# hikvision_nvr_downloader - مكتبة hikvision_nvr_downloader للغة APL",
]

_HIKVISION_NVR_DOWNLOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hikvision_nvr_downloader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIKVISION_NVR_DOWNLOADER_CONSTS:
        return HIKVISION_NVR_DOWNLOADER_CONSTS[word]
    if word in HIKVISION_NVR_DOWNLOADER_FUNCS:
        return HIKVISION_NVR_DOWNLOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIKVISION_NVR_DOWNLOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIKVISION_NVR_DOWNLOADER_TOKEN.sub(_hikvision_nvr_downloader_replace, text)
