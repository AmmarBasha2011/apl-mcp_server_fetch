Last updated: 2026-12-04

# مكتبة mcp_server_fetch للغة APL

مكتبة mcp_server_fetch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mcp_server_fetch`.

## التثبيت

```
عمار مكتبة تحميل mcp_server_fetch
```

أو من داخل مشروعك:

```apl
استورد mcp_server_fetch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mcp_server_fetch`، فلازم تكون متسطبة:

```
pip install mcp-server-fetch
```

## الكلمات اللي بتضيفها

**69 عنصراً عربياً** (الدوال: 42، الثوابت: 27).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكب_سيرفير_فيتش_الوليست_بارس_الويد_هوست` | `mcp_server_fetch.allowlist.parse_allowed_host` | دالة |
| `مكب_سيرفير_فيتش_الوليست_ريفوس_ونليستيد_ديستيناتيون` | `mcp_server_fetch.allowlist.refuse_unlisted_destination` | دالة |
| `مكب_سيرفير_فيتش_الوليست_نورماليز_الويد_هوست` | `mcp_server_fetch.allowlist.normalize_allowed_host` | دالة |
| `مكب_سيرفير_فيتش_الوليست_نورماليز_الويد_هوستس` | `mcp_server_fetch.allowlist.normalize_allowed_hosts` | دالة |
| `مكب_سيرفير_فيتش_الوليست_هوست_هل_الويد` | `mcp_server_fetch.allowlist.host_is_allowed` | دالة |
| `مكب_سيرفير_فيتش_بينينج_بين_ديريكت_كونيكتيونس` | `mcp_server_fetch.pinning.pin_direct_connections` | دالة |
| `مكب_سيرفير_فيتش_بينينج_بينيد_باكيند` | `mcp_server_fetch.pinning.PinnedBackend` | دالة |
| `مكب_سيرفير_فيتش_بينينج_بينيد_باكيند_كونيكت_تكب` | `mcp_server_fetch.pinning.PinnedBackend.connect_tcp` | دالة |
| `مكب_سيرفير_فيتش_بينينج_بينيد_باكيند_كونيكت_ونيكس_سوكيت` | `mcp_server_fetch.pinning.PinnedBackend.connect_unix_socket` | دالة |
| `مكب_سيرفير_فيتش_بينينج_بينيد_باكيند_نوم` | `mcp_server_fetch.pinning.PinnedBackend.sleep` | دالة |
| `مكب_سيرفير_فيتش_بينينج_بينيد_ترانسبورت` | `mcp_server_fetch.pinning.PinnedTransport` | دالة |
| `مكب_سيرفير_فيتش_ترانسبورت_شغّل` | `mcp_server_fetch.transport.run` | دالة |
| `مكب_سيرفير_فيتش_ترانسبورت_لوكالهوست_وريجين_ميدليوار` | `mcp_server_fetch.transport.LocalhostOriginMiddleware` | دالة |
| `مكب_سيرفير_فيتش_ترانسبورت_هتب_يندبوينت` | `mcp_server_fetch.transport.http_endpoint` | دالة |
| `مكب_سيرفير_فيتش_ترانسبورت_وريجين_الويد` | `mcp_server_fetch.transport.origin_allowed` | دالة |
| `مكب_سيرفير_فيتش_تيتل_باج_تيتل` | `mcp_server_fetch.title.page_title` | دالة |
| `مكب_سيرفير_فيتش_تيتل_ويث_باج_تيتل` | `mcp_server_fetch.title.with_page_title` | دالة |
| `مكب_سيرفير_فيتش_ريدابيليتي_جس_جافاسكريبت_دير` | `mcp_server_fetch.readability_js.javascript_dir` | دالة |
| `مكب_سيرفير_فيتش_ريدابيليتي_جس_نود_مسار` | `mcp_server_fetch.readability_js.node_path` | دالة |
| `مكب_سيرفير_فيتش_ريدابيليتي_جس_يكستراكت_ارتيكل` | `mcp_server_fetch.readability_js.extract_article` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_إنشاء_سيرفير` | `mcp_server_fetch.server.create_server` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_اقرأ_كابيد` | `mcp_server_fetch.server.read_capped` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_باونديد_ينفلاتير` | `mcp_server_fetch.server.BoundedInflater` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_باونديد_ينفلاتير_ديكومبريس` | `mcp_server_fetch.server.BoundedInflater.decompress` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_باونديد_ينفلاتير_فلوش` | `mcp_server_fetch.server.BoundedInflater.flush` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_تدفق_جلب` | `mcp_server_fetch.server.stream_get` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_تشيك_مي_اوتونوماوسلي_فيتش_ورل` | `mcp_server_fetch.server.check_may_autonomously_fetch_url` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_جلب_روبوتس_تكست_ورل` | `mcp_server_fetch.server.get_robots_txt_url` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_ديكلاريد_طول` | `mcp_server_fetch.server.declared_length` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_ديكود_باج` | `mcp_server_fetch.server.decode_page` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_ديكود_نص` | `mcp_server_fetch.server.decode_text` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_ريجيكت_ونكنون_ناميس` | `mcp_server_fetch.server.reject_unknown_names` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_سيرف` | `mcp_server_fetch.server.serve` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_فيتش_ورل` | `mcp_server_fetch.server.fetch_url` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_ماك_كلينت` | `mcp_server_fetch.server.make_client` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_نورماليز_بروكسي_ورل` | `mcp_server_fetch.server.normalize_proxy_url` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_نورماليز_بروكسي_ينف` | `mcp_server_fetch.server.normalize_proxy_env` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_يكستراكت_كونتينت_فروم_هتمل` | `mcp_server_fetch.server.extract_content_from_html` | دالة |
| `مكب_سيرفير_فيتش_سيرفير_ينفلاتير_فور` | `mcp_server_fetch.server.inflater_for` | دالة |
| `مكب_سيرفير_فيتش_مهلة_بارس_مهلة_مس` | `mcp_server_fetch.timeout.parse_timeout_ms` | دالة |
| `مكب_سيرفير_فيتش_مهلة_مهلة_مس_فروم_ينف` | `mcp_server_fetch.timeout.timeout_ms_from_env` | دالة |
| `مكب_سيرفير_فيتش_مين` | `mcp_server_fetch.main` | دالة |
| `مكب_سيرفير_فيتش_MAX_مهلة_MS` | `mcp_server_fetch.MAX_TIMEOUT_MS` | ثابت |
| `مكب_سيرفير_فيتش_MIN_مهلة_MS` | `mcp_server_fetch.MIN_TIMEOUT_MS` | ثابت |
| `مكب_سيرفير_فيتش_افتراضي_مهلة_MS` | `mcp_server_fetch.DEFAULT_TIMEOUT_MS` | ثابت |
| `مكب_سيرفير_فيتش_بينينج_كونيكتيون_محاولة_DELAY` | `mcp_server_fetch.pinning.CONNECTION_ATTEMPT_DELAY` | ثابت |
| `مكب_سيرفير_فيتش_ترانسبورت_افتراضي_HOST` | `mcp_server_fetch.transport.DEFAULT_HOST` | ثابت |
| `مكب_سيرفير_فيتش_ترانسبورت_افتراضي_PORT` | `mcp_server_fetch.transport.DEFAULT_PORT` | ثابت |
| `مكب_سيرفير_فيتش_ريدابيليتي_جس_KILL_مهلة_ثوانٍ` | `mcp_server_fetch.readability_js.KILL_TIMEOUT_SECONDS` | ثابت |
| `مكب_سيرفير_فيتش_ريدابيليتي_جس_MIN_NODE_MAJOR` | `mcp_server_fetch.readability_js.MIN_NODE_MAJOR` | ثابت |
| `مكب_سيرفير_فيتش_ريدابيليتي_جس_فيرسيون_مهلة_ثوانٍ` | `mcp_server_fetch.readability_js.VERSION_TIMEOUT_SECONDS` | ثابت |
| `مكب_سيرفير_فيتش_ريدابيليتي_جس_يكستراكت_مهلة_ثوانٍ` | `mcp_server_fetch.readability_js.EXTRACT_TIMEOUT_SECONDS` | ثابت |
| `مكب_سيرفير_فيتش_ريدابيليتي_جس_ينستال_مهلة_ثوانٍ` | `mcp_server_fetch.readability_js.INSTALL_TIMEOUT_SECONDS` | ثابت |
| `مكب_سيرفير_فيتش_سيرفير_FETCH_TOOL_ديسكريبتيون` | `mcp_server_fetch.server.FETCH_TOOL_DESCRIPTION` | ثابت |
| `مكب_سيرفير_فيتش_سيرفير_MAX_ريسبونس_BYTES` | `mcp_server_fetch.server.MAX_RESPONSE_BYTES` | ثابت |
| `مكب_سيرفير_فيتش_سيرفير_MAX_مهلة_MS` | `mcp_server_fetch.server.MAX_TIMEOUT_MS` | ثابت |
| `مكب_سيرفير_فيتش_سيرفير_MIN_مهلة_MS` | `mcp_server_fetch.server.MIN_TIMEOUT_MS` | ثابت |
| `مكب_سيرفير_فيتش_سيرفير_افتراضي_USER_AGENT_اوتونوماوس` | `mcp_server_fetch.server.DEFAULT_USER_AGENT_AUTONOMOUS` | ثابت |
| `مكب_سيرفير_فيتش_سيرفير_افتراضي_USER_AGENT_مانوال` | `mcp_server_fetch.server.DEFAULT_USER_AGENT_MANUAL` | ثابت |
| `مكب_سيرفير_فيتش_سيرفير_افتراضي_مهلة_MS` | `mcp_server_fetch.server.DEFAULT_TIMEOUT_MS` | ثابت |
| `مكب_سيرفير_فيتش_سيرفير_اكسيبت_ينكودينج` | `mcp_server_fetch.server.ACCEPT_ENCODING` | ثابت |
| `مكب_سيرفير_فيتش_سيرفير_سيرفير_فيرسيون` | `mcp_server_fetch.server.SERVER_VERSION` | ثابت |
| `مكب_سيرفير_فيتش_سيرفير_ماركدون_اكسيبت` | `mcp_server_fetch.server.MARKDOWN_ACCEPT` | ثابت |
| `مكب_سيرفير_فيتش_سيرفير_ينفاليد_بارامس` | `mcp_server_fetch.server.INVALID_PARAMS` | ثابت |
| `مكب_سيرفير_فيتش_مهلة_ENV` | `mcp_server_fetch.TIMEOUT_ENV` | ثابت |
| `مكب_سيرفير_فيتش_مهلة_MAX_مهلة_MS` | `mcp_server_fetch.timeout.MAX_TIMEOUT_MS` | ثابت |
| `مكب_سيرفير_فيتش_مهلة_MIN_مهلة_MS` | `mcp_server_fetch.timeout.MIN_TIMEOUT_MS` | ثابت |
| `مكب_سيرفير_فيتش_مهلة_افتراضي_مهلة_MS` | `mcp_server_fetch.timeout.DEFAULT_TIMEOUT_MS` | ثابت |
| `مكب_سيرفير_فيتش_مهلة_مهلة_ENV` | `mcp_server_fetch.timeout.TIMEOUT_ENV` | ثابت |
