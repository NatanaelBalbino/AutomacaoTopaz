
import uuid


FIELD_ORDER = (
    "First Name",
    "Last Name",
    "Address",
    "City",
    "State",
    "Zip Code",
    "Phone #",
    "SSN",
    "Username",
    "Password",
    "Confirm",
)


def unique_username(prefix: str = "tpz") -> str:
    """Gera um Username único curto (<= 14 chars) para respeitar o limite do ParaBank."""
    suffix = uuid.uuid4().hex[:8]
    clean_prefix = prefix.replace("_", "")[:6]
    return f"{clean_prefix}{suffix}"


def default_user_data(username: str | None = None, password: str = "Senha@123") -> dict[str, str]:
    """Retorna um conjunto válido e representativo para os 11 campos do formulário."""
    return {
        "First Name": "Maria",
        "Last Name": "Silva",
        "Address": "123 Main St",
        "City": "Austin",
        "State": "TX",
        "Zip Code": "78701",
        "Phone #": "5125550199",
        "SSN": "123-45-6789",
        "Username": username if username is not None else unique_username("tpz"),
        "Password": password,
        "Confirm": password,
    }


def empty_user_data() -> dict[str, str]:
    """Retorna todos os 11 campos vazios."""
    return {field: "" for field in FIELD_ORDER}


def repeated_char_string(prefix: str, length: int = 255) -> str:
    """Gera uma string com comprimento exato usando prefixo + preenchimento."""
    if len(prefix) >= length:
        return prefix[:length]
    return prefix + ("a" * (length - len(prefix)))
