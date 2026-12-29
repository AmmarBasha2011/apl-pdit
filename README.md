Last updated: 2026-12-08

# مكتبة pdit للغة APL

مكتبة pdit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pdit`.

## التثبيت

```
عمار مكتبة تحميل pdit
```

أو من داخل مشروعك:

```apl
استورد pdit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pdit`، فلازم تكون متسطبة:

```
pip install pdit
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بديت_سيرفير_احذف_سيسيون` | `pdit.server.delete_session` | دالة |
| `بديت_سيرفير_جلب_ور_إنشاء_سيسيون` | `pdit.server.get_or_create_session` | دالة |
| `بديت_سيرفير_ريكوير_توكين` | `pdit.server.require_token` | دالة |
| `بديت_سيرفير_ساف_ملف` | `pdit.server.save_file` | دالة |
| `بديت_سيرفير_ساف_ملف_ريكويست` | `pdit.server.SaveFileRequest` | دالة |
| `بديت_سيرفير_سيجنال_شوتدون` | `pdit.server.signal_shutdown` | دالة |
| `بديت_سيرفير_سيرف_فرونتيند` | `pdit.server.serve_frontend` | دالة |
| `بديت_سيرفير_سيسيون` | `pdit.server.Session` | دالة |
| `بديت_سيرفير_شوتدون_كل_سيسيونس` | `pdit.server.shutdown_all_sessions` | دالة |
| `بديت_سيرفير_قائمة_فيليس` | `pdit.server.list_files` | دالة |
| `بديت_سيرفير_قائمة_فيليس_ريسبونس` | `pdit.server.ListFilesResponse` | دالة |
| `بديت_سيرفير_ليفيسبان` | `pdit.server.lifespan` | دالة |
| `بديت_سيرفير_هل_خطأ_نتيجة` | `pdit.server.is_error_result` | دالة |
| `بديت_سيرفير_ويبسوكيت_سيسيون` | `pdit.server.websocket_session` | دالة |
| `بديت_كلي_بدء` | `pdit.cli.start` | دالة |
| `بديت_كلي_جد_افيلابل_بورت` | `pdit.cli.find_available_port` | دالة |
| `بديت_كلي_ريسولف_ديمو_سكريبت_مسار` | `pdit.cli.resolve_demo_script_path` | دالة |
| `بديت_كلي_سيرفير` | `pdit.cli.Server` | دالة |
| `بديت_كلي_سيرفير_شغّل_ين_ثريد` | `pdit.cli.Server.run_in_thread` | دالة |
| `بديت_كلي_سيرفير_ينستال_سيجنال_هاندليرس` | `pdit.cli.Server.install_signal_handlers` | دالة |
| `بديت_كلي_مين` | `pdit.cli.main` | دالة |
| `بديت_كلي_مين_كوماند` | `pdit.cli.main_command` | دالة |
| `بديت_كلي_ينسور_سكريبت_يكسيستس` | `pdit.cli.ensure_script_exists` | دالة |
| `بديت_ملف_واتشير_ملف_تشانجيد_يفينت` | `pdit.file_watcher.FileChangedEvent` | دالة |
| `بديت_ملف_واتشير_ملف_خطأ_يفينت` | `pdit.file_watcher.FileErrorEvent` | دالة |
| `بديت_ملف_واتشير_ملف_ديليتيد_يفينت` | `pdit.file_watcher.FileDeletedEvent` | دالة |
| `بديت_ملف_واتشير_ملف_واتشير` | `pdit.file_watcher.FileWatcher` | دالة |
| `بديت_ملف_واتشير_ملف_واتشير_واتش_ويث_ينيتيال` | `pdit.file_watcher.FileWatcher.watch_with_initial` | دالة |
| `بديت_ملف_واتشير_ملف_يفينت` | `pdit.file_watcher.FileEvent` | دالة |
| `بديت_ملف_واتشير_ينيتيال_ملف_يفينت` | `pdit.file_watcher.InitialFileEvent` | دالة |
| `بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور` | `pdit.ipython_executor.IPythonExecutor` | دالة |
| `بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_انتظار_ريدي` | `pdit.ipython_executor.IPythonExecutor.wait_ready` | دالة |
| `بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_بدء` | `pdit.ipython_executor.IPythonExecutor.start` | دالة |
| `بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_ريسيت` | `pdit.ipython_executor.IPythonExecutor.reset` | دالة |
| `بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_شوتدون` | `pdit.ipython_executor.IPythonExecutor.shutdown` | دالة |
| `بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_يكسيكوت_سكريبت` | `pdit.ipython_executor.IPythonExecutor.execute_script` | دالة |
| `بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_ينتيروبت` | `pdit.ipython_executor.IPythonExecutor.interrupt` | دالة |
| `بديت_يكسبورتير_جينيرات_هتمل` | `pdit.exporter.generate_html` | دالة |
| `بديت_يكسبورتير_يكسبورت_سكريبت` | `pdit.exporter.export_script` | دالة |
| `بديت_يكسبورتير_يكسيكوت_سكريبت` | `pdit.exporter.execute_script` | دالة |
