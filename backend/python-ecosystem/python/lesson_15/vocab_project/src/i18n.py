TRANSLATIONS = {
    "ru": {
        "menu_login": "Войти",
        "menu_register": "Зарегистрироваться",
        "menu_exit": "Выход",
        "welcome": "Добро пожаловать, {name}!",
        "invalid_choice": "Неверный выбор. Попробуйте ещё раз.",
    },

    "uz": {
        "menu_login": "Kirish",
        "menu_register": "Ro'yhatdan o'tish",
        "menu_exit": "Chiqish",
        "welcome": "Xush kelibsiz, {name}!",
        "invalid_choice": "Noto'g'ri tanlov. Qaytadan urinib ko'ring.",
    },
}


def t(key, lang="ru", **kwargs):
    lang = (lang or "ru").lower()

    if lang not in TRANSLATIONS:
        lang = "ru"

    text = TRANSLATIONS[lang].get(
        key,
        TRANSLATIONS["ru"].get(key, key)
    )

    try:
        return text.format(**kwargs)
    except (KeyError, ValueError, IndexError):
        return text
    