"""مولّد تلقائياً — مكتبة imouapi لـ APL.

مكتبة imouapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imouapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMOUAPI_FUNCS = {
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت": "imouapi.api.ImouAPIClient",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_بيند_ديفيك_ليف": "imouapi.api.ImouAPIClient.async_api_bindDeviceLive",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_جلب_الارم_ميساج": "imouapi.api.ImouAPIClient.async_api_getAlarmMessage",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_جلب_ديفيك_بوير_معلومات": "imouapi.api.ImouAPIClient.async_api_getDevicePowerInfo",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_جلب_ديفيك_كاميرا_ستاتوس": "imouapi.api.ImouAPIClient.async_api_getDeviceCameraStatus",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_جلب_ليف_تدفق_معلومات": "imouapi.api.ImouAPIClient.async_api_getLiveStreamInfo",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_جلب_ميساج_رد_نداء": "imouapi.api.ImouAPIClient.async_api_getMessageCallback",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_جلب_نيغت_فيسيون_نمط": "imouapi.api.ImouAPIClient.async_api_getNightVisionMode",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ديفيك_PTZ_معلومات": "imouapi.api.ImouAPIClient.async_api_devicePTZInfo",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ديفيك_أساس_ديتيل_قائمة": "imouapi.api.ImouAPIClient.async_api_deviceBaseDetailList",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ديفيك_أساس_قائمة": "imouapi.api.ImouAPIClient.async_api_deviceBaseList",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ديفيك_افتح_ديتيل_قائمة": "imouapi.api.ImouAPIClient.async_api_deviceOpenDetailList",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ديفيك_افتح_قائمة": "imouapi.api.ImouAPIClient.async_api_deviceOpenList",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ديفيك_ستوراج": "imouapi.api.ImouAPIClient.async_api_deviceStorage",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ديفيك_سدكارد_ستاتوس": "imouapi.api.ImouAPIClient.async_api_deviceSdcardStatus",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ديفيك_ونلين": "imouapi.api.ImouAPIClient.async_api_deviceOnline",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ريستارت_ديفيك": "imouapi.api.ImouAPIClient.async_api_restartDevice",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ضبط_ديفيك_سناب_ينهانسيد": "imouapi.api.ImouAPIClient.async_api_setDeviceSnapEnhanced",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ضبط_ديفيك_كاميرا_ستاتوس": "imouapi.api.ImouAPIClient.async_api_setDeviceCameraStatus",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ضبط_ميساج_رد_نداء_عند": "imouapi.api.ImouAPIClient.async_api_setMessageCallbackOn",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ضبط_ميساج_رد_نداء_وف": "imouapi.api.ImouAPIClient.async_api_setMessageCallbackOff",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ضبط_نيغت_فيسيون_نمط": "imouapi.api.ImouAPIClient.async_api_setNightVisionMode",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_قائمة_ديفيك_ابيليتي": "imouapi.api.ImouAPIClient.async_api_listDeviceAbility",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_كونترول_لوكاتيون_PTZ": "imouapi.api.ImouAPIClient.async_api_controlLocationPTZ",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_كونترول_موف_PTZ": "imouapi.api.ImouAPIClient.async_api_controlMovePTZ",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ليف_قائمة": "imouapi.api.ImouAPIClient.async_api_liveList",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ابي_ونبيند_ليف": "imouapi.api.ImouAPIClient.async_api_unbindLive",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ديسكونيكت": "imouapi.api.ImouAPIClient.async_disconnect",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_ريكونيكت": "imouapi.api.ImouAPIClient.async_reconnect",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_اسينك_كونيكت": "imouapi.api.ImouAPIClient.async_connect",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_جلب_أساس_ورل": "imouapi.api.ImouAPIClient.get_base_url",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_جلب_سيسيون": "imouapi.api.ImouAPIClient.get_session",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_جلب_مهلة": "imouapi.api.ImouAPIClient.get_timeout",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_ضبط_أساس_ورل": "imouapi.api.ImouAPIClient.set_base_url",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_ضبط_ريداكت_سجل_ميساجيس": "imouapi.api.ImouAPIClient.set_redact_log_messages",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_ضبط_سجل_هتب_ريكويستس": "imouapi.api.ImouAPIClient.set_log_http_requests",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_ضبط_سيسيون": "imouapi.api.ImouAPIClient.set_session",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_ضبط_مهلة": "imouapi.api.ImouAPIClient.set_timeout",
    "باي_موجة_ثالثة_ابي_يماو_API_كلينت_هل_كونيكتيد": "imouapi.api.ImouAPIClient.is_connected",
    "باي_موجة_ثالثة_ديفيك_يماو_ديسكوفير_سيرفيك": "imouapi.device.ImouDiscoverService",
    "باي_موجة_ثالثة_ديفيك_يماو_ديسكوفير_سيرفيك_اسينك_ديسكوفير_ديفيسيس": "imouapi.device.ImouDiscoverService.async_discover_devices",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك": "imouapi.device.ImouDevice",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_إلى_نص": "imouapi.device.ImouDevice.to_string",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_اسينك_جلب_بيانات": "imouapi.device.ImouDevice.async_get_data",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_اسينك_ريفريش_ستاتوس": "imouapi.device.ImouDevice.async_refresh_status",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_اسينك_واكيوب": "imouapi.device.ImouDevice.async_wakeup",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_اسينك_ينيتياليز": "imouapi.device.ImouDevice.async_initialize",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_ابي_كلينت": "imouapi.device.ImouDevice.get_api_client",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_اسم": "imouapi.device.ImouDevice.get_name",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_انتظار_بعد_واكيوب": "imouapi.device.ImouDevice.get_wait_after_wakeup",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_دياجنوستيكس": "imouapi.device.ImouDevice.get_diagnostics",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_ديفيك_يد": "imouapi.device.ImouDevice.get_device_id",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_ستاتوس": "imouapi.device.ImouDevice.get_status",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_سليبابل": "imouapi.device.ImouDevice.get_sleepable",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_سينسور_حسب_اسم": "imouapi.device.ImouDevice.get_sensor_by_name",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_سينسورس_حسب_بلاتفورم": "imouapi.device.ImouDevice.get_sensors_by_platform",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_فيرموار": "imouapi.device.ImouDevice.get_firmware",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_كاميرا_انتظار_قبل_دونلود": "imouapi.device.ImouDevice.get_camera_wait_before_download",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_كل_سينسورس": "imouapi.device.ImouDevice.get_all_sensors",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_مانوفاكتورير": "imouapi.device.ImouDevice.get_manufacturer",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_جلب_موديل": "imouapi.device.ImouDevice.get_model",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_ضبط_اسم": "imouapi.device.ImouDevice.set_name",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_ضبط_انتظار_بعد_واكيوب": "imouapi.device.ImouDevice.set_wait_after_wakeup",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_ضبط_كاميرا_انتظار_قبل_دونلود": "imouapi.device.ImouDevice.set_camera_wait_before_download",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_ضبط_ينابليد": "imouapi.device.ImouDevice.set_enabled",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_فرّغ": "imouapi.device.ImouDevice.dump",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_هل_ونلين": "imouapi.device.ImouDevice.is_online",
    "باي_موجة_ثالثة_ديفيك_يماو_ديفيك_هل_ينابليد": "imouapi.device.ImouDevice.is_enabled",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_بوتون": "imouapi.device_entity.ImouButton",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_بوتون_اسينك_بريس": "imouapi.device_entity.ImouButton.async_press",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_بوتون_اسينك_حدّث": "imouapi.device_entity.ImouButton.async_update",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_بيناري_سينسور": "imouapi.device_entity.ImouBinarySensor",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_بيناري_سينسور_اسينك_حدّث": "imouapi.device_entity.ImouBinarySensor.async_update",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_بيناري_سينسور_هل_عند": "imouapi.device_entity.ImouBinarySensor.is_on",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سويتش": "imouapi.device_entity.ImouSwitch",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سويتش_اسينك_توجل": "imouapi.device_entity.ImouSwitch.async_toggle",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سويتش_اسينك_تورن_عند": "imouapi.device_entity.ImouSwitch.async_turn_on",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سويتش_اسينك_تورن_وف": "imouapi.device_entity.ImouSwitch.async_turn_off",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سويتش_اسينك_حدّث": "imouapi.device_entity.ImouSwitch.async_update",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سويتش_هل_عند": "imouapi.device_entity.ImouSwitch.is_on",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سيرين": "imouapi.device_entity.ImouSiren",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سيرين_اسينك_توجل": "imouapi.device_entity.ImouSiren.async_toggle",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سيرين_اسينك_تورن_عند": "imouapi.device_entity.ImouSiren.async_turn_on",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سيرين_اسينك_تورن_وف": "imouapi.device_entity.ImouSiren.async_turn_off",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سيرين_اسينك_حدّث": "imouapi.device_entity.ImouSiren.async_update",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سيرين_هل_عند": "imouapi.device_entity.ImouSiren.is_on",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سيليكت": "imouapi.device_entity.ImouSelect",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سيليكت_اسينك_حدّث": "imouapi.device_entity.ImouSelect.async_update",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سيليكت_اسينك_سيليكت_خيار": "imouapi.device_entity.ImouSelect.async_select_option",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سيليكت_جلب_افيلابل_خيارات": "imouapi.device_entity.ImouSelect.get_available_options",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سيليكت_جلب_كورينت_خيار": "imouapi.device_entity.ImouSelect.get_current_option",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سينسور": "imouapi.device_entity.ImouSensor",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سينسور_اسينك_حدّث": "imouapi.device_entity.ImouSensor.async_update",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_سينسور_جلب_حالة": "imouapi.device_entity.ImouSensor.get_state",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_كاميرا": "imouapi.device_entity.ImouCamera",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_كاميرا_اسينك_أغلق_تدفق": "imouapi.device_entity.ImouCamera.async_close_stream",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_كاميرا_اسينك_افتح_تدفق": "imouapi.device_entity.ImouCamera.async_open_stream",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_كاميرا_اسينك_جلب_تدفق_ورل": "imouapi.device_entity.ImouCamera.async_get_stream_url",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_كاميرا_اسينك_جلب_يكسيستينج_تدفق": "imouapi.device_entity.ImouCamera.async_get_existing_stream",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_كاميرا_اسينك_جلب_يماج": "imouapi.device_entity.ImouCamera.async_get_image",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_كاميرا_اسينك_حدّث": "imouapi.device_entity.ImouCamera.async_update",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_كاميرا_اسينك_سيرفيك_بتز_لوكاتيون": "imouapi.device_entity.ImouCamera.async_service_ptz_location",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_كاميرا_اسينك_سيرفيك_بتز_موف": "imouapi.device_entity.ImouCamera.async_service_ptz_move",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_ينتيتي": "imouapi.device_entity.ImouEntity",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_ينتيتي_اسينك_حدّث": "imouapi.device_entity.ImouEntity.async_update",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_ينتيتي_جلب_اتريبوتيس": "imouapi.device_entity.ImouEntity.get_attributes",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_ينتيتي_جلب_اسم": "imouapi.device_entity.ImouEntity.get_name",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_ينتيتي_جلب_ديسكريبتيون": "imouapi.device_entity.ImouEntity.get_description",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_ينتيتي_جلب_ديفيك_يد": "imouapi.device_entity.ImouEntity.get_device_id",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_ينتيتي_ضبط_ديفيك": "imouapi.device_entity.ImouEntity.set_device",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_ينتيتي_ضبط_ينابليد": "imouapi.device_entity.ImouEntity.set_enabled",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_ينتيتي_هل_وبداتيد": "imouapi.device_entity.ImouEntity.is_updated",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_يماو_ينتيتي_هل_ينابليد": "imouapi.device_entity.ImouEntity.is_enabled",
    "باي_موجة_ثالثة_كلي_اسينك_شغّل_كوماند": "imouapi.cli.async_run_command",
    "باي_موجة_ثالثة_كلي_يماو_كلي": "imouapi.cli.ImouCli",
    "باي_موجة_ثالثة_كلي_يماو_كلي_بارس_كوماند_سطر": "imouapi.cli.ImouCli.parse_command_line",
    "باي_موجة_ثالثة_كلي_يماو_كلي_برينت_وساج": "imouapi.cli.ImouCli.print_usage",
    "باي_موجة_ثالثة_كلي_يماو_كلي_شغّل_كوماند": "imouapi.cli.ImouCli.run_command",
    "باي_موجة_ثالثة_يكسيبتيونس_API_خطأ": "imouapi.exceptions.APIError",
    "باي_موجة_ثالثة_يكسيبتيونس_API_خطأ_جلب_تيتل": "imouapi.exceptions.APIError.get_title",
    "باي_موجة_ثالثة_يكسيبتيونس_ديفيك_وفلين": "imouapi.exceptions.DeviceOffline",
    "باي_موجة_ثالثة_يكسيبتيونس_ديفيك_وفلين_جلب_تيتل": "imouapi.exceptions.DeviceOffline.get_title",
    "باي_موجة_ثالثة_يكسيبتيونس_كونيكتيون_فيليد": "imouapi.exceptions.ConnectionFailed",
    "باي_موجة_ثالثة_يكسيبتيونس_كونيكتيون_فيليد_جلب_تيتل": "imouapi.exceptions.ConnectionFailed.get_title",
    "باي_موجة_ثالثة_يكسيبتيونس_نوت_اوثوريزيد": "imouapi.exceptions.NotAuthorized",
    "باي_موجة_ثالثة_يكسيبتيونس_نوت_اوثوريزيد_جلب_تيتل": "imouapi.exceptions.NotAuthorized.get_title",
    "باي_موجة_ثالثة_يكسيبتيونس_نوت_كونيكتيد": "imouapi.exceptions.NotConnected",
    "باي_موجة_ثالثة_يكسيبتيونس_نوت_كونيكتيد_جلب_تيتل": "imouapi.exceptions.NotConnected.get_title",
    "باي_موجة_ثالثة_يكسيبتيونس_يماو_استثناء": "imouapi.exceptions.ImouException",
    "باي_موجة_ثالثة_يكسيبتيونس_يماو_استثناء_إلى_نص": "imouapi.exceptions.ImouException.to_string",
    "باي_موجة_ثالثة_يكسيبتيونس_يماو_استثناء_تراسيباك": "imouapi.exceptions.ImouException.traceback",
    "باي_موجة_ثالثة_يكسيبتيونس_يماو_استثناء_جلب_تيتل": "imouapi.exceptions.ImouException.get_title",
    "باي_موجة_ثالثة_يكسيبتيونس_ينفاليد_ريسبونس": "imouapi.exceptions.InvalidResponse",
    "باي_موجة_ثالثة_يكسيبتيونس_ينفاليد_ريسبونس_جلب_تيتل": "imouapi.exceptions.InvalidResponse.get_title",
    "باي_موجة_ثالثة_يكسيبتيونس_ينفاليد_كونفيجوراتيون": "imouapi.exceptions.InvalidConfiguration",
    "باي_موجة_ثالثة_يكسيبتيونس_ينفاليد_كونفيجوراتيون_جلب_تيتل": "imouapi.exceptions.InvalidConfiguration.get_title",
}

IMOUAPI_CONSTS = {
    "باي_موجة_ثالثة_ابي_API_URL": "imouapi.api.API_URL",
    "باي_موجة_ثالثة_ابي_MAX_ريتريس": "imouapi.api.MAX_RETRIES",
    "باي_موجة_ثالثة_ابي_افتراضي_مهلة": "imouapi.api.DEFAULT_TIMEOUT",
    "باي_موجة_ثالثة_ديفيك_WAIT_AFTER_WAKE_UP": "imouapi.device.WAIT_AFTER_WAKE_UP",
    "باي_موجة_ثالثة_ديفيك_كاميرا_WAIT_قبل_دونلود": "imouapi.device.CAMERA_WAIT_BEFORE_DOWNLOAD",
    "باي_موجة_ثالثة_ديفيك_ينتيتي_كاميرا_WAIT_قبل_دونلود": "imouapi.device_entity.CAMERA_WAIT_BEFORE_DOWNLOAD",
    "باي_موجة_ثالثة_كونست_API_URL": "imouapi.const.API_URL",
    "باي_موجة_ثالثة_كونست_MAX_ريتريس": "imouapi.const.MAX_RETRIES",
    "باي_موجة_ثالثة_كونست_WAIT_AFTER_WAKE_UP": "imouapi.const.WAIT_AFTER_WAKE_UP",
    "باي_موجة_ثالثة_كونست_افتراضي_مهلة": "imouapi.const.DEFAULT_TIMEOUT",
    "باي_موجة_ثالثة_كونست_كاميرا_WAIT_قبل_دونلود": "imouapi.const.CAMERA_WAIT_BEFORE_DOWNLOAD",
}

IMPORT_MODULES = ['imouapi', 'imouapi.api', 'imouapi.cli', 'imouapi.const', 'imouapi.device', 'imouapi.device_entity', 'imouapi.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:imouapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMOUAPI_HELP = [
    "# imouapi - مكتبة imouapi للغة APL",
]

_IMOUAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _imouapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMOUAPI_CONSTS:
        return IMOUAPI_CONSTS[word]
    if word in IMOUAPI_FUNCS:
        return IMOUAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMOUAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMOUAPI_TOKEN.sub(_imouapi_replace, text)
