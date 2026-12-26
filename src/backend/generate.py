import secrets
import string


def generate_password(
    length: int = 16,
    lower: bool = True,
    upper: bool = True,
    digits: bool = True,
    symbols: bool = True,
) -> str:
    pools = []
    if lower:
        pools.append(string.ascii_lowercase)
    if upper:
        pools.append(string.ascii_uppercase)
    if digits:
        pools.append(string.digits)
    if symbols:
        pools.append(string.punctuation)
    if not pools:
        pools = [string.ascii_letters + string.digits]

    alphabet = "".join(pools)
    if length <= len(pools):
        return "".join(secrets.choice(alphabet) for _ in range(length))

    # гарантируем хотя бы по одному символу из каждого выбранного набора
    chars = [secrets.choice(pool) for pool in pools]
    chars += [secrets.choice(alphabet) for _ in range(length - len(chars))]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)
