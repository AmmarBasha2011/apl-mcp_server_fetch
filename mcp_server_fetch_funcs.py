"""مولّد تلقائياً — مكتبة mcp_server_fetch لـ APL.

مكتبة mcp_server_fetch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_server_fetch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_SERVER_FETCH_FUNCS = {
    "مكب_سيرفير_فيتش_الوليست_بارس_الويد_هوست": "mcp_server_fetch.allowlist.parse_allowed_host",
    "مكب_سيرفير_فيتش_الوليست_ريفوس_ونليستيد_ديستيناتيون": "mcp_server_fetch.allowlist.refuse_unlisted_destination",
    "مكب_سيرفير_فيتش_الوليست_نورماليز_الويد_هوست": "mcp_server_fetch.allowlist.normalize_allowed_host",
    "مكب_سيرفير_فيتش_الوليست_نورماليز_الويد_هوستس": "mcp_server_fetch.allowlist.normalize_allowed_hosts",
    "مكب_سيرفير_فيتش_الوليست_هوست_هل_الويد": "mcp_server_fetch.allowlist.host_is_allowed",
    "مكب_سيرفير_فيتش_بينينج_بين_ديريكت_كونيكتيونس": "mcp_server_fetch.pinning.pin_direct_connections",
    "مكب_سيرفير_فيتش_بينينج_بينيد_باكيند": "mcp_server_fetch.pinning.PinnedBackend",
    "مكب_سيرفير_فيتش_بينينج_بينيد_باكيند_كونيكت_تكب": "mcp_server_fetch.pinning.PinnedBackend.connect_tcp",
    "مكب_سيرفير_فيتش_بينينج_بينيد_باكيند_كونيكت_ونيكس_سوكيت": "mcp_server_fetch.pinning.PinnedBackend.connect_unix_socket",
    "مكب_سيرفير_فيتش_بينينج_بينيد_باكيند_نوم": "mcp_server_fetch.pinning.PinnedBackend.sleep",
    "مكب_سيرفير_فيتش_بينينج_بينيد_ترانسبورت": "mcp_server_fetch.pinning.PinnedTransport",
    "مكب_سيرفير_فيتش_ترانسبورت_شغّل": "mcp_server_fetch.transport.run",
    "مكب_سيرفير_فيتش_ترانسبورت_لوكالهوست_وريجين_ميدليوار": "mcp_server_fetch.transport.LocalhostOriginMiddleware",
    "مكب_سيرفير_فيتش_ترانسبورت_هتب_يندبوينت": "mcp_server_fetch.transport.http_endpoint",
    "مكب_سيرفير_فيتش_ترانسبورت_وريجين_الويد": "mcp_server_fetch.transport.origin_allowed",
    "مكب_سيرفير_فيتش_تيتل_باج_تيتل": "mcp_server_fetch.title.page_title",
    "مكب_سيرفير_فيتش_تيتل_ويث_باج_تيتل": "mcp_server_fetch.title.with_page_title",
    "مكب_سيرفير_فيتش_ريدابيليتي_جس_جافاسكريبت_دير": "mcp_server_fetch.readability_js.javascript_dir",
    "مكب_سيرفير_فيتش_ريدابيليتي_جس_نود_مسار": "mcp_server_fetch.readability_js.node_path",
    "مكب_سيرفير_فيتش_ريدابيليتي_جس_يكستراكت_ارتيكل": "mcp_server_fetch.readability_js.extract_article",
    "مكب_سيرفير_فيتش_سيرفير_إنشاء_سيرفير": "mcp_server_fetch.server.create_server",
    "مكب_سيرفير_فيتش_سيرفير_اقرأ_كابيد": "mcp_server_fetch.server.read_capped",
    "مكب_سيرفير_فيتش_سيرفير_باونديد_ينفلاتير": "mcp_server_fetch.server.BoundedInflater",
    "مكب_سيرفير_فيتش_سيرفير_باونديد_ينفلاتير_ديكومبريس": "mcp_server_fetch.server.BoundedInflater.decompress",
    "مكب_سيرفير_فيتش_سيرفير_باونديد_ينفلاتير_فلوش": "mcp_server_fetch.server.BoundedInflater.flush",
    "مكب_سيرفير_فيتش_سيرفير_تدفق_جلب": "mcp_server_fetch.server.stream_get",
    "مكب_سيرفير_فيتش_سيرفير_تشيك_مي_اوتونوماوسلي_فيتش_ورل": "mcp_server_fetch.server.check_may_autonomously_fetch_url",
    "مكب_سيرفير_فيتش_سيرفير_جلب_روبوتس_تكست_ورل": "mcp_server_fetch.server.get_robots_txt_url",
    "مكب_سيرفير_فيتش_سيرفير_ديكلاريد_طول": "mcp_server_fetch.server.declared_length",
    "مكب_سيرفير_فيتش_سيرفير_ديكود_باج": "mcp_server_fetch.server.decode_page",
    "مكب_سيرفير_فيتش_سيرفير_ديكود_نص": "mcp_server_fetch.server.decode_text",
    "مكب_سيرفير_فيتش_سيرفير_ريجيكت_ونكنون_ناميس": "mcp_server_fetch.server.reject_unknown_names",
    "مكب_سيرفير_فيتش_سيرفير_سيرف": "mcp_server_fetch.server.serve",
    "مكب_سيرفير_فيتش_سيرفير_فيتش_ورل": "mcp_server_fetch.server.fetch_url",
    "مكب_سيرفير_فيتش_سيرفير_ماك_كلينت": "mcp_server_fetch.server.make_client",
    "مكب_سيرفير_فيتش_سيرفير_نورماليز_بروكسي_ورل": "mcp_server_fetch.server.normalize_proxy_url",
    "مكب_سيرفير_فيتش_سيرفير_نورماليز_بروكسي_ينف": "mcp_server_fetch.server.normalize_proxy_env",
    "مكب_سيرفير_فيتش_سيرفير_يكستراكت_كونتينت_فروم_هتمل": "mcp_server_fetch.server.extract_content_from_html",
    "مكب_سيرفير_فيتش_سيرفير_ينفلاتير_فور": "mcp_server_fetch.server.inflater_for",
    "مكب_سيرفير_فيتش_مهلة_بارس_مهلة_مس": "mcp_server_fetch.timeout.parse_timeout_ms",
    "مكب_سيرفير_فيتش_مهلة_مهلة_مس_فروم_ينف": "mcp_server_fetch.timeout.timeout_ms_from_env",
    "مكب_سيرفير_فيتش_مين": "mcp_server_fetch.main",
}

MCP_SERVER_FETCH_CONSTS = {
    "مكب_سيرفير_فيتش_MAX_مهلة_MS": "mcp_server_fetch.MAX_TIMEOUT_MS",
    "مكب_سيرفير_فيتش_MIN_مهلة_MS": "mcp_server_fetch.MIN_TIMEOUT_MS",
    "مكب_سيرفير_فيتش_افتراضي_مهلة_MS": "mcp_server_fetch.DEFAULT_TIMEOUT_MS",
    "مكب_سيرفير_فيتش_بينينج_كونيكتيون_محاولة_DELAY": "mcp_server_fetch.pinning.CONNECTION_ATTEMPT_DELAY",
    "مكب_سيرفير_فيتش_ترانسبورت_افتراضي_HOST": "mcp_server_fetch.transport.DEFAULT_HOST",
    "مكب_سيرفير_فيتش_ترانسبورت_افتراضي_PORT": "mcp_server_fetch.transport.DEFAULT_PORT",
    "مكب_سيرفير_فيتش_ريدابيليتي_جس_KILL_مهلة_ثوانٍ": "mcp_server_fetch.readability_js.KILL_TIMEOUT_SECONDS",
    "مكب_سيرفير_فيتش_ريدابيليتي_جس_MIN_NODE_MAJOR": "mcp_server_fetch.readability_js.MIN_NODE_MAJOR",
    "مكب_سيرفير_فيتش_ريدابيليتي_جس_فيرسيون_مهلة_ثوانٍ": "mcp_server_fetch.readability_js.VERSION_TIMEOUT_SECONDS",
    "مكب_سيرفير_فيتش_ريدابيليتي_جس_يكستراكت_مهلة_ثوانٍ": "mcp_server_fetch.readability_js.EXTRACT_TIMEOUT_SECONDS",
    "مكب_سيرفير_فيتش_ريدابيليتي_جس_ينستال_مهلة_ثوانٍ": "mcp_server_fetch.readability_js.INSTALL_TIMEOUT_SECONDS",
    "مكب_سيرفير_فيتش_سيرفير_FETCH_TOOL_ديسكريبتيون": "mcp_server_fetch.server.FETCH_TOOL_DESCRIPTION",
    "مكب_سيرفير_فيتش_سيرفير_MAX_ريسبونس_BYTES": "mcp_server_fetch.server.MAX_RESPONSE_BYTES",
    "مكب_سيرفير_فيتش_سيرفير_MAX_مهلة_MS": "mcp_server_fetch.server.MAX_TIMEOUT_MS",
    "مكب_سيرفير_فيتش_سيرفير_MIN_مهلة_MS": "mcp_server_fetch.server.MIN_TIMEOUT_MS",
    "مكب_سيرفير_فيتش_سيرفير_افتراضي_USER_AGENT_اوتونوماوس": "mcp_server_fetch.server.DEFAULT_USER_AGENT_AUTONOMOUS",
    "مكب_سيرفير_فيتش_سيرفير_افتراضي_USER_AGENT_مانوال": "mcp_server_fetch.server.DEFAULT_USER_AGENT_MANUAL",
    "مكب_سيرفير_فيتش_سيرفير_افتراضي_مهلة_MS": "mcp_server_fetch.server.DEFAULT_TIMEOUT_MS",
    "مكب_سيرفير_فيتش_سيرفير_اكسيبت_ينكودينج": "mcp_server_fetch.server.ACCEPT_ENCODING",
    "مكب_سيرفير_فيتش_سيرفير_سيرفير_فيرسيون": "mcp_server_fetch.server.SERVER_VERSION",
    "مكب_سيرفير_فيتش_سيرفير_ماركدون_اكسيبت": "mcp_server_fetch.server.MARKDOWN_ACCEPT",
    "مكب_سيرفير_فيتش_سيرفير_ينفاليد_بارامس": "mcp_server_fetch.server.INVALID_PARAMS",
    "مكب_سيرفير_فيتش_مهلة_ENV": "mcp_server_fetch.TIMEOUT_ENV",
    "مكب_سيرفير_فيتش_مهلة_MAX_مهلة_MS": "mcp_server_fetch.timeout.MAX_TIMEOUT_MS",
    "مكب_سيرفير_فيتش_مهلة_MIN_مهلة_MS": "mcp_server_fetch.timeout.MIN_TIMEOUT_MS",
    "مكب_سيرفير_فيتش_مهلة_افتراضي_مهلة_MS": "mcp_server_fetch.timeout.DEFAULT_TIMEOUT_MS",
    "مكب_سيرفير_فيتش_مهلة_مهلة_ENV": "mcp_server_fetch.timeout.TIMEOUT_ENV",
}

IMPORT_MODULES = ['mcp_server_fetch', 'mcp_server_fetch.allowlist', 'mcp_server_fetch.pinning', 'mcp_server_fetch.readability_js', 'mcp_server_fetch.server', 'mcp_server_fetch.timeout', 'mcp_server_fetch.title', 'mcp_server_fetch.transport']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_server_fetch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_SERVER_FETCH_HELP = [
    "# mcp_server_fetch - مكتبة mcp_server_fetch للغة APL",
]

_MCP_SERVER_FETCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_server_fetch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_SERVER_FETCH_CONSTS:
        return MCP_SERVER_FETCH_CONSTS[word]
    if word in MCP_SERVER_FETCH_FUNCS:
        return MCP_SERVER_FETCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_SERVER_FETCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_SERVER_FETCH_TOKEN.sub(_mcp_server_fetch_replace, text)
