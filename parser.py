import string


CHARSETS: dict[str, str] = {
    "?l": string.ascii_lowercase,
    "?u": string.ascii_uppercase,
    "?d": string.digits,
    "?s": string.punctuation,
    "?a": (
        string.ascii_lowercase
        + string.ascii_uppercase
        + string.digits
        + string.punctuation
        + " "
    )
}

def parse_mask(mask: str) -> list[str]:
    if not mask:
        raise ValueError("Маска не должна быть пустой")
    
    pools: list[str] = []
    i = 0
    while i < len(mask):
        if mask[i] == "?":
            if i + 1 >= len(mask):
                raise ValueError("Незавершённый токен '?' в конце маски")
            specifier = mask[i : i + 2]
            if specifier == "??":
                pools.append("?")
            elif specifier in CHARSETS:
                pools.append(CHARSETS[specifier])
            else:
                raise ValueError(f"Неизвестный токен маски: {specifier}")
            i += 2
        else:
            pools.append(mask[i])
            i += 1
    return pools