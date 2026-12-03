import re
from contextvars import ContextVar

from data.translations_en import EN, PATTERNS

LANGS = ("es", "en")
DEFAULT_LANG = "es"
LANG_COOKIE = "nefro_lang"
SKIP_KEYS = {"icon", "href", "key", "id", "tone", "next", "value"}

_current = ContextVar("lang", default=DEFAULT_LANG)
_patterns = [(re.compile(pattern), template) for pattern, template in PATTERNS]


def normalize(value: str | None) -> str | None:
    return value if value in LANGS else None


def resolve(query_value: str | None, cookie_value: str | None) -> str:
    return normalize(query_value) or normalize(cookie_value) or DEFAULT_LANG


def set_lang(lang: str) -> None:
    _current.set(normalize(lang) or DEFAULT_LANG)


def get_lang() -> str:
    return _current.get()


def t(text, lang: str | None = None):
    lang = lang or get_lang()
    if lang == DEFAULT_LANG or not isinstance(text, str):
        return text
    if text in EN:
        return EN[text]
    for pattern, template in _patterns:
        match = pattern.fullmatch(text)
        if match:
            return template.format(*(t(group, lang) for group in match.groups()))
    return text


def tr(obj, lang: str | None = None):
    lang = lang or get_lang()
    if lang == DEFAULT_LANG:
        return obj
    if isinstance(obj, str):
        return t(obj, lang)
    if isinstance(obj, dict):
        return {key: value if key in SKIP_KEYS else tr(value, lang) for key, value in obj.items()}
    if isinstance(obj, (list, tuple)):
        return type(obj)(tr(value, lang) for value in obj)
    return obj


class Localized:
    def __init__(self, module):
        self._module = module

    def __getattr__(self, name):
        return tr(getattr(self._module, name))
