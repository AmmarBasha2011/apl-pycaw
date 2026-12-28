"""مولّد تلقائياً — مكتبة pycaw لـ APL.

مكتبة pycaw للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pycaw، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCAW_FUNCS = {
    "بيكاو_ابي_اوديوبوليسي_I_اوديو_سيسيون_كونترول": "pycaw.api.audiopolicy.IAudioSessionControl",
    "بيكاو_ابي_اوديوبوليسي_I_اوديو_سيسيون_كونترول_2": "pycaw.api.audiopolicy.IAudioSessionControl2",
    "بيكاو_ابي_اوديوبوليسي_I_اوديو_سيسيون_ماناجير": "pycaw.api.audiopolicy.IAudioSessionManager",
    "بيكاو_ابي_اوديوبوليسي_I_اوديو_سيسيون_ماناجير_2": "pycaw.api.audiopolicy.IAudioSessionManager2",
    "بيكاو_ابي_اوديوبوليسي_I_اوديو_سيسيون_نوتيفيكاتيون": "pycaw.api.audiopolicy.IAudioSessionNotification",
    "بيكاو_ابي_اوديوبوليسي_I_اوديو_سيسيون_يفينتس": "pycaw.api.audiopolicy.IAudioSessionEvents",
    "بيكاو_ابي_اوديوبوليسي_I_اوديو_سيسيون_ينوميراتور": "pycaw.api.audiopolicy.IAudioSessionEnumerator",
    "بيكاو_ابي_اوديوبوليسي_I_اوديو_فولوم_دوك_نوتيفيكاتيون": "pycaw.api.audiopolicy.IAudioVolumeDuckNotification",
    "بيكاو_ابي_اوديوكلينت_I_اوديو_كلينت": "pycaw.api.audioclient.IAudioClient",
    "بيكاو_ابي_اوديوكلينت_I_تشانيل_اوديو_فولوم": "pycaw.api.audioclient.IChannelAudioVolume",
    "بيكاو_ابي_اوديوكلينت_I_سيمبل_اوديو_فولوم": "pycaw.api.audioclient.ISimpleAudioVolume",
    "بيكاو_ابي_اوديوكلينت_ديبيند_وافيفورماتيكس": "pycaw.api.audioclient.depend.WAVEFORMATEX",
    "بيكاو_ابي_بوليسيكونفيج_I_بوليسي_إعداد": "pycaw.api.policyconfig.IPolicyConfig",
    "بيكاو_ابي_بوليسيكونفيج_I_بوليسي_إعداد_فيستا": "pycaw.api.policyconfig.IPolicyConfigVista",
    "بيكاو_ابي_مديفيسيبي_IMM_ديفيك": "pycaw.api.mmdeviceapi.IMMDevice",
    "بيكاو_ابي_مديفيسيبي_IMM_ديفيك_كوليكتيون": "pycaw.api.mmdeviceapi.IMMDeviceCollection",
    "بيكاو_ابي_مديفيسيبي_IMM_ديفيك_ينوميراتور": "pycaw.api.mmdeviceapi.IMMDeviceEnumerator",
    "بيكاو_ابي_مديفيسيبي_IMM_نوتيفيكاتيون_كلينت": "pycaw.api.mmdeviceapi.IMMNotificationClient",
    "بيكاو_ابي_مديفيسيبي_IMM_يندبوينت": "pycaw.api.mmdeviceapi.IMMEndpoint",
    "بيكاو_ابي_مديفيسيبي_ديبيند_I_بروبيرتي_ستور": "pycaw.api.mmdeviceapi.depend.IPropertyStore",
    "بيكاو_ابي_مديفيسيبي_ديبيند_ستروكتوريس_بروبفاريانت": "pycaw.api.mmdeviceapi.depend.structures.PROPVARIANT",
    "بيكاو_ابي_مديفيسيبي_ديبيند_ستروكتوريس_بروبفاريانت_UNION": "pycaw.api.mmdeviceapi.depend.structures.PROPVARIANT_UNION",
    "بيكاو_ابي_مديفيسيبي_ديبيند_ستروكتوريس_بروبفاريانت_امسح": "pycaw.api.mmdeviceapi.depend.structures.PROPVARIANT.clear",
    "بيكاو_ابي_مديفيسيبي_ديبيند_ستروكتوريس_بروبفاريانت_جلب_قيمة": "pycaw.api.mmdeviceapi.depend.structures.PROPVARIANT.GetValue",
    "بيكاو_ابي_مديفيسيبي_ديبيند_ستروكتوريس_بروبيرتيكي": "pycaw.api.mmdeviceapi.depend.structures.PROPERTYKEY",
    "بيكاو_ابي_يندبوينتفولوم_I_اوديو_ميتير_ينفورماتيون": "pycaw.api.endpointvolume.IAudioMeterInformation",
    "بيكاو_ابي_يندبوينتفولوم_I_اوديو_يندبوينت_فولوم": "pycaw.api.endpointvolume.IAudioEndpointVolume",
    "بيكاو_ابي_يندبوينتفولوم_I_اوديو_يندبوينت_فولوم_رد_نداء": "pycaw.api.endpointvolume.IAudioEndpointVolumeCallback",
    "بيكاو_ابي_يندبوينتفولوم_ديبيند_AUDIO_فولوم_نوتيفيكاتيون_DATA": "pycaw.api.endpointvolume.depend.AUDIO_VOLUME_NOTIFICATION_DATA",
    "بيكاو_كالباكس_MM_نوتيفيكاتيون_كلينت": "pycaw.callbacks.MMNotificationClient",
    "بيكاو_كالباكس_MM_نوتيفيكاتيون_كلينت_عند_افتراضي_ديفيك_تشانجيد": "pycaw.callbacks.MMNotificationClient.OnDefaultDeviceChanged",
    "بيكاو_كالباكس_MM_نوتيفيكاتيون_كلينت_عند_افتراضي_ديفيك_تشانجيد_2": "pycaw.callbacks.MMNotificationClient.on_default_device_changed",
    "بيكاو_كالباكس_MM_نوتيفيكاتيون_كلينت_عند_بروبيرتي_قيمة_تشانجيد": "pycaw.callbacks.MMNotificationClient.OnPropertyValueChanged",
    "بيكاو_كالباكس_MM_نوتيفيكاتيون_كلينت_عند_بروبيرتي_قيمة_تشانجيد_2": "pycaw.callbacks.MMNotificationClient.on_property_value_changed",
    "بيكاو_كالباكس_MM_نوتيفيكاتيون_كلينت_عند_ديفيك_اديد": "pycaw.callbacks.MMNotificationClient.OnDeviceAdded",
    "بيكاو_كالباكس_MM_نوتيفيكاتيون_كلينت_عند_ديفيك_اديد_2": "pycaw.callbacks.MMNotificationClient.on_device_added",
    "بيكاو_كالباكس_MM_نوتيفيكاتيون_كلينت_عند_ديفيك_حالة_تشانجيد": "pycaw.callbacks.MMNotificationClient.OnDeviceStateChanged",
    "بيكاو_كالباكس_MM_نوتيفيكاتيون_كلينت_عند_ديفيك_حالة_تشانجيد_2": "pycaw.callbacks.MMNotificationClient.on_device_state_changed",
    "بيكاو_كالباكس_MM_نوتيفيكاتيون_كلينت_عند_ديفيك_ريموفيد": "pycaw.callbacks.MMNotificationClient.OnDeviceRemoved",
    "بيكاو_كالباكس_MM_نوتيفيكاتيون_كلينت_عند_ديفيك_ريموفيد_2": "pycaw.callbacks.MMNotificationClient.on_device_removed",
    "بيكاو_كالباكس_اوديو_سيسيون_نوتيفيكاتيون": "pycaw.callbacks.AudioSessionNotification",
    "بيكاو_كالباكس_اوديو_سيسيون_نوتيفيكاتيون_عند_سيسيون_كريتيد": "pycaw.callbacks.AudioSessionNotification.OnSessionCreated",
    "بيكاو_كالباكس_اوديو_سيسيون_نوتيفيكاتيون_عند_سيسيون_كريتيد_2": "pycaw.callbacks.AudioSessionNotification.on_session_created",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس": "pycaw.callbacks.AudioSessionEvents",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_تشانيل_فولوم_تشانجيد": "pycaw.callbacks.AudioSessionEvents.OnChannelVolumeChanged",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_تشانيل_فولوم_تشانجيد_2": "pycaw.callbacks.AudioSessionEvents.on_channel_volume_changed",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_جراوبينج_بارام_تشانجيد": "pycaw.callbacks.AudioSessionEvents.OnGroupingParamChanged",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_جراوبينج_بارام_تشانجيد_2": "pycaw.callbacks.AudioSessionEvents.on_grouping_param_changed",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_حالة_تشانجيد": "pycaw.callbacks.AudioSessionEvents.OnStateChanged",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_حالة_تشانجيد_2": "pycaw.callbacks.AudioSessionEvents.on_state_changed",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_ديسبلي_اسم_تشانجيد": "pycaw.callbacks.AudioSessionEvents.OnDisplayNameChanged",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_ديسبلي_اسم_تشانجيد_2": "pycaw.callbacks.AudioSessionEvents.on_display_name_changed",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_سيسيون_ديسكونيكتيد": "pycaw.callbacks.AudioSessionEvents.OnSessionDisconnected",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_سيسيون_ديسكونيكتيد_2": "pycaw.callbacks.AudioSessionEvents.on_session_disconnected",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_سيمبل_فولوم_تشانجيد": "pycaw.callbacks.AudioSessionEvents.OnSimpleVolumeChanged",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_سيمبل_فولوم_تشانجيد_2": "pycaw.callbacks.AudioSessionEvents.on_simple_volume_changed",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_يكون_مسار_تشانجيد": "pycaw.callbacks.AudioSessionEvents.OnIconPathChanged",
    "بيكاو_كالباكس_اوديو_سيسيون_يفينتس_عند_يكون_مسار_تشانجيد_2": "pycaw.callbacks.AudioSessionEvents.on_icon_path_changed",
    "بيكاو_كالباكس_اوديو_يندبوينت_فولوم_رد_نداء": "pycaw.callbacks.AudioEndpointVolumeCallback",
    "بيكاو_كالباكس_اوديو_يندبوينت_فولوم_رد_نداء_عند_نوتيفي": "pycaw.callbacks.AudioEndpointVolumeCallback.OnNotify",
    "بيكاو_كالباكس_اوديو_يندبوينت_فولوم_رد_نداء_عند_نوتيفي_2": "pycaw.callbacks.AudioEndpointVolumeCallback.on_notify",
    "بيكاو_كونستانتس_E_بيانات_فلو": "pycaw.constants.EDataFlow",
    "بيكاو_كونستانتس_E_رول": "pycaw.constants.ERole",
    "بيكاو_كونستانتس_STGM": "pycaw.constants.STGM",
    "بيكاو_كونستانتس_اودكلنت_شاريمود": "pycaw.constants.AUDCLNT_SHAREMODE",
    "بيكاو_كونستانتس_اوديو_ديفيك_حالة": "pycaw.constants.AudioDeviceState",
    "بيكاو_كونستانتس_اوديو_سيسيون_حالة": "pycaw.constants.AudioSessionState",
    "بيكاو_كونستانتس_ديفيك_STATE": "pycaw.constants.DEVICE_STATE",
    "بيكاو_ماجيك_فور_سيسيون_ين_سيسيونس": "pycaw.magic.for_session_in_sessions",
    "بيكاو_ماجيك_ماجيك_اب": "pycaw.magic.MagicApp",
    "بيكاو_ماجيك_ماجيك_اب_أضف_ماجيك_روت_سيسيون": "pycaw.magic.MagicApp.add_magic_root_session",
    "بيكاو_ماجيك_ماجيك_سيسيون": "pycaw.magic.MagicSession",
    "بيكاو_ماجيك_ماجيك_سيسيون_ينيتياليز": "pycaw.magic.MagicSession.initialize",
    "بيكاو_ماجيك_ماجيك_ماناجير": "pycaw.magic.MagicManager",
    "بيكاو_ماجيك_ماجيك_ماناجير_أضف_ماجيك_اب": "pycaw.magic.MagicManager.add_magic_app",
    "بيكاو_ماجيك_ماجيك_ماناجير_احذف_سيسيون": "pycaw.magic.MagicManager.remove_session",
    "بيكاو_ماجيك_ماجيك_ماناجير_عند_سيسيون_كريتيد": "pycaw.magic.MagicManager.OnSessionCreated",
    "بيكاو_ماجيك_ماجيك_ماناجير_فعّل_ماجيك": "pycaw.magic.MagicManager.activate_magic",
    "بيكاو_ماجيك_ماجيك_ماناجير_كلين_وب": "pycaw.magic.MagicManager.clean_up",
    "بيكاو_ماجيك_ماجيك_ماناجير_ماجيك_سيسيون": "pycaw.magic.MagicManager.magic_session",
    "بيكاو_ماجيك_ماجيك_ماناجير_نص": "pycaw.magic.MagicManager.str",
    "بيكاو_ماجيك_ماجيك_ماناجير_ونريجيستير_كل": "pycaw.magic.MagicManager.unregister_all",
    "بيكاو_ماجيك_ماجيك_ماناجير_يمبتي_تراش": "pycaw.magic.MagicManager.empty_trash",
    "بيكاو_وتيلس_اوديو_ديفيك": "pycaw.utils.AudioDevice",
    "بيكاو_وتيلس_اوديو_سيسيون": "pycaw.utils.AudioSession",
    "بيكاو_وتيلس_اوديو_سيسيون_تشانيل_اوديو_فولوم": "pycaw.utils.AudioSession.channelAudioVolume",
    "بيكاو_وتيلس_اوديو_سيسيون_ريجيستير_نوتيفيكاتيون": "pycaw.utils.AudioSession.register_notification",
    "بيكاو_وتيلس_اوديو_سيسيون_ونريجيستير_نوتيفيكاتيون": "pycaw.utils.AudioSession.unregister_notification",
    "بيكاو_وتيلس_اوديو_وتيليتيس": "pycaw.utils.AudioUtilities",
    "بيكاو_وتيلس_اوديو_وتيليتيس_إنشاء_ديفيك": "pycaw.utils.AudioUtilities.CreateDevice",
    "بيكاو_وتيلس_اوديو_وتيليتيس_جلب_اوديو_سيسيون_ماناجير": "pycaw.utils.AudioUtilities.GetAudioSessionManager",
    "بيكاو_وتيلس_اوديو_وتيليتيس_جلب_بروسيس_سيسيون": "pycaw.utils.AudioUtilities.GetProcessSession",
    "بيكاو_وتيلس_اوديو_وتيليتيس_جلب_ديفيك_ينوميراتور": "pycaw.utils.AudioUtilities.GetDeviceEnumerator",
    "بيكاو_وتيلس_اوديو_وتيليتيس_جلب_سبيكيرس": "pycaw.utils.AudioUtilities.GetSpeakers",
    "بيكاو_وتيلس_اوديو_وتيليتيس_جلب_كل_ديفيسيس": "pycaw.utils.AudioUtilities.GetAllDevices",
    "بيكاو_وتيلس_اوديو_وتيليتيس_جلب_كل_سيسيونس": "pycaw.utils.AudioUtilities.GetAllSessions",
    "بيكاو_وتيلس_اوديو_وتيليتيس_جلب_ميكروفون": "pycaw.utils.AudioUtilities.GetMicrophone",
    "بيكاو_وتيلس_اوديو_وتيليتيس_جلب_يندبوينت_بيانات_فلو": "pycaw.utils.AudioUtilities.GetEndpointDataFlow",
    "بيكاو_وتيلس_اوديو_وتيليتيس_ضبط_افتراضي_ديفيك": "pycaw.utils.AudioUtilities.SetDefaultDevice",
}

PYCAW_CONSTS = {
    "بيكاو_كونستانتس_STGM_STGM_READ": "pycaw.constants.STGM.STGM_READ",
    "بيكاو_كونستانتس_اودكلنت_شاريمود_اودكلنت_شاريمود_شاريد": "pycaw.constants.AUDCLNT_SHAREMODE.AUDCLNT_SHAREMODE_SHARED",
    "بيكاو_كونستانتس_اودكلنت_شاريمود_اودكلنت_شاريمود_يكسكلوسيف": "pycaw.constants.AUDCLNT_SHAREMODE.AUDCLNT_SHAREMODE_EXCLUSIVE",
    "بيكاو_كونستانتس_ديفيك_STATE_MASK_ALL": "pycaw.constants.DEVICE_STATE.MASK_ALL",
    "بيكاو_كونستانتس_ديفيك_STATE_اكتيف": "pycaw.constants.DEVICE_STATE.ACTIVE",
    "بيكاو_كونستانتس_ديفيك_STATE_ديسابليد": "pycaw.constants.DEVICE_STATE.DISABLED",
    "بيكاو_كونستانتس_ديفيك_STATE_نوتبريسينت": "pycaw.constants.DEVICE_STATE.NOTPRESENT",
    "بيكاو_كونستانتس_ديفيك_STATE_ونبلوجيد": "pycaw.constants.DEVICE_STATE.UNPLUGGED",
}

IMPORT_MODULES = ['pycaw']
IMPORT_CHECK = r"(?<![\w.])(?:pycaw)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCAW_HELP = [
    "# pycaw - مكتبة pycaw للغة APL",
]

_PYCAW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pycaw_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCAW_CONSTS:
        return PYCAW_CONSTS[word]
    if word in PYCAW_FUNCS:
        return PYCAW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCAW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCAW_TOKEN.sub(_pycaw_replace, text)
