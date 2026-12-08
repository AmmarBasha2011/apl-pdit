"""مولّد تلقائياً — مكتبة pdit لـ APL.

مكتبة pdit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDIT_FUNCS = {
    "بديت_سيرفير_احذف_سيسيون": "pdit.server.delete_session",
    "بديت_سيرفير_جلب_ور_إنشاء_سيسيون": "pdit.server.get_or_create_session",
    "بديت_سيرفير_ريكوير_توكين": "pdit.server.require_token",
    "بديت_سيرفير_ساف_ملف": "pdit.server.save_file",
    "بديت_سيرفير_ساف_ملف_ريكويست": "pdit.server.SaveFileRequest",
    "بديت_سيرفير_سيجنال_شوتدون": "pdit.server.signal_shutdown",
    "بديت_سيرفير_سيرف_فرونتيند": "pdit.server.serve_frontend",
    "بديت_سيرفير_سيسيون": "pdit.server.Session",
    "بديت_سيرفير_شوتدون_كل_سيسيونس": "pdit.server.shutdown_all_sessions",
    "بديت_سيرفير_قائمة_فيليس": "pdit.server.list_files",
    "بديت_سيرفير_قائمة_فيليس_ريسبونس": "pdit.server.ListFilesResponse",
    "بديت_سيرفير_ليفيسبان": "pdit.server.lifespan",
    "بديت_سيرفير_هل_خطأ_نتيجة": "pdit.server.is_error_result",
    "بديت_سيرفير_ويبسوكيت_سيسيون": "pdit.server.websocket_session",
    "بديت_كلي_بدء": "pdit.cli.start",
    "بديت_كلي_جد_افيلابل_بورت": "pdit.cli.find_available_port",
    "بديت_كلي_ريسولف_ديمو_سكريبت_مسار": "pdit.cli.resolve_demo_script_path",
    "بديت_كلي_سيرفير": "pdit.cli.Server",
    "بديت_كلي_سيرفير_شغّل_ين_ثريد": "pdit.cli.Server.run_in_thread",
    "بديت_كلي_سيرفير_ينستال_سيجنال_هاندليرس": "pdit.cli.Server.install_signal_handlers",
    "بديت_كلي_مين": "pdit.cli.main",
    "بديت_كلي_مين_كوماند": "pdit.cli.main_command",
    "بديت_كلي_ينسور_سكريبت_يكسيستس": "pdit.cli.ensure_script_exists",
    "بديت_ملف_واتشير_ملف_تشانجيد_يفينت": "pdit.file_watcher.FileChangedEvent",
    "بديت_ملف_واتشير_ملف_خطأ_يفينت": "pdit.file_watcher.FileErrorEvent",
    "بديت_ملف_واتشير_ملف_ديليتيد_يفينت": "pdit.file_watcher.FileDeletedEvent",
    "بديت_ملف_واتشير_ملف_واتشير": "pdit.file_watcher.FileWatcher",
    "بديت_ملف_واتشير_ملف_واتشير_واتش_ويث_ينيتيال": "pdit.file_watcher.FileWatcher.watch_with_initial",
    "بديت_ملف_واتشير_ملف_يفينت": "pdit.file_watcher.FileEvent",
    "بديت_ملف_واتشير_ينيتيال_ملف_يفينت": "pdit.file_watcher.InitialFileEvent",
    "بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور": "pdit.ipython_executor.IPythonExecutor",
    "بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_انتظار_ريدي": "pdit.ipython_executor.IPythonExecutor.wait_ready",
    "بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_بدء": "pdit.ipython_executor.IPythonExecutor.start",
    "بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_ريسيت": "pdit.ipython_executor.IPythonExecutor.reset",
    "بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_شوتدون": "pdit.ipython_executor.IPythonExecutor.shutdown",
    "بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_يكسيكوت_سكريبت": "pdit.ipython_executor.IPythonExecutor.execute_script",
    "بديت_يبيثون_يكسيكوتور_I_بيثون_يكسيكوتور_ينتيروبت": "pdit.ipython_executor.IPythonExecutor.interrupt",
    "بديت_يكسبورتير_جينيرات_هتمل": "pdit.exporter.generate_html",
    "بديت_يكسبورتير_يكسبورت_سكريبت": "pdit.exporter.export_script",
    "بديت_يكسبورتير_يكسيكوت_سكريبت": "pdit.exporter.execute_script",
}

PDIT_CONSTS = {
}

IMPORT_MODULES = ['pdit', 'pdit.cli', 'pdit.exporter', 'pdit.file_watcher', 'pdit.ipython_executor', 'pdit.server']
IMPORT_CHECK = r"(?<![\w.])(?:pdit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDIT_HELP = [
    "# pdit - مكتبة pdit للغة APL",
]

_PDIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDIT_CONSTS:
        return PDIT_CONSTS[word]
    if word in PDIT_FUNCS:
        return PDIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDIT_TOKEN.sub(_pdit_replace, text)
