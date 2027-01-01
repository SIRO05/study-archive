import hashlib
import hmac
import secrets
import uuid

from src.storage import DATA_DIR, load_json, save_json


ITERATIONS = 600_000
USERS_FILE = DATA_DIR / "users.json"


def _derive_digest(password: str, salt_hex: str) -> str:
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt_hex),
        ITERATIONS
    )

    return digest.hex()


def _public_user(user: dict) -> dict:
    return {
        key: value
        for key, value in user.items()
        if key != "password_hash"
    }


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = _derive_digest(password, salt)

    return f"{salt}${digest}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt, expected_digest = stored_hash.split("$")

        actual_digest = _derive_digest(password, salt)

        return hmac.compare_digest(
            actual_digest,
            expected_digest
        )

    except (ValueError, TypeError, AttributeError):
        return False


def register_user(
    login: str,
    password: str,
    lang: str = "ru"
) -> dict:

    if not isinstance(login, str):
        raise ValueError("Login must be a string.")

    if not isinstance(password, str):
        raise ValueError("Password must be a string.")

    login = login.strip().lower()

    if not login:
        raise ValueError("Login cannot be empty.")

    if len(password) < 6:
        raise ValueError("Password must contain at least 6 characters.")

    lang = lang.lower() if isinstance(lang, str) else "ru"

    if lang not in ("ru", "uz"):
        lang = "ru"

    users = load_json(USERS_FILE, [])

    if not isinstance(users, list):
        raise ValueError("Invalid users database format.")

    if any(user.get("login") == login for user in users):
        raise ValueError("This login is already registered.")

    user = {
        "id": str(uuid.uuid4()),
        "login": login,
        "password_hash": hash_password(password),
        "lang": lang
    }

    users.append(user)
    save_json(USERS_FILE, users)

    return _public_user(user)


def authenticate_user(login: str, password: str) -> dict | None:

    if not isinstance(login, str) or not isinstance(password, str):
        return None

    login = login.strip().lower()

    if not login:
        return None

    users = load_json(USERS_FILE, [])

    if not isinstance(users, list):
        return None

    for user in users:
        if not isinstance(user, dict):
            continue

        if user.get("login") == login:
            stored_hash = user.get("password_hash")

            if verify_password(password, stored_hash):
                return _public_user(user)

            return None

    return None


def set_user_lang(user_id: str, lang: str) -> dict:
    lang = lang.strip().lower() if isinstance(lang, str) else ""
    if lang not in ("ru", "uz"):
        raise ValueError("Unsupported language.")

    users = load_json(USERS_FILE, [])

    if not isinstance(users, list):
        raise ValueError("Invalid users database format.")

    for user in users:
        if not isinstance(user, dict):
            continue

        if user.get("id") == user_id:
            user["lang"] = lang

            save_json(USERS_FILE, users)

            return _public_user(user)

    raise ValueError("User not found.")
