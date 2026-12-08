"""مولّد تلقائياً — مكتبة fastmcp_http لـ APL.

مكتبة fastmcp_http للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastmcp_http، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTMCP_HTTP_FUNCS = {
    "فاستمكب_هتب_سيرفير_فاست_MCP_هتب_سيرفير": "fastmcp_http.server.FastMCPHttpServer",
    "فاستمكب_هتب_سيرفير_فاست_MCP_هتب_سيرفير_ريجيستير_سيرفير": "fastmcp_http.server.FastMCPHttpServer.register_server",
    "فاستمكب_هتب_سيرفير_فاست_MCP_هتب_سيرفير_شغّل_هتب": "fastmcp_http.server.FastMCPHttpServer.run_http",
    "فاستمكب_هتب_كلينت_سيرفير": "fastmcp_http.client.Server",
    "فاستمكب_هتب_كلينت_فاست_MCP_هتب_كلينت": "fastmcp_http.client.FastMCPHttpClient",
    "فاستمكب_هتب_كلينت_فاست_MCP_هتب_كلينت_استدعاء_تول": "fastmcp_http.client.FastMCPHttpClient.call_tool",
    "فاستمكب_هتب_كلينت_فاست_MCP_هتب_كلينت_اقرأ_ريساورك": "fastmcp_http.client.FastMCPHttpClient.read_resource",
    "فاستمكب_هتب_كلينت_فاست_MCP_هتب_كلينت_جلب_برومبت": "fastmcp_http.client.FastMCPHttpClient.get_prompt",
    "فاستمكب_هتب_كلينت_فاست_MCP_هتب_كلينت_قائمة_برومبتس": "fastmcp_http.client.FastMCPHttpClient.list_prompts",
    "فاستمكب_هتب_كلينت_فاست_MCP_هتب_كلينت_قائمة_تولس": "fastmcp_http.client.FastMCPHttpClient.list_tools",
    "فاستمكب_هتب_كلينت_فاست_MCP_هتب_كلينت_قائمة_ريساورسيس": "fastmcp_http.client.FastMCPHttpClient.list_resources",
    "فاستمكب_هتب_كلينت_فاست_MCP_هتب_كلينت_قائمة_سيرفيرس": "fastmcp_http.client.FastMCPHttpClient.list_servers",
}

FASTMCP_HTTP_CONSTS = {
}

IMPORT_MODULES = ['fastmcp_http', 'fastmcp_http.client', 'fastmcp_http.server']
IMPORT_CHECK = r"(?<![\w.])(?:fastmcp_http)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTMCP_HTTP_HELP = [
    "# fastmcp_http - مكتبة fastmcp_http للغة APL",
]

_FASTMCP_HTTP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastmcp_http_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTMCP_HTTP_CONSTS:
        return FASTMCP_HTTP_CONSTS[word]
    if word in FASTMCP_HTTP_FUNCS:
        return FASTMCP_HTTP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTMCP_HTTP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTMCP_HTTP_TOKEN.sub(_fastmcp_http_replace, text)
