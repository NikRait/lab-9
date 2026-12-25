import re
from collections.abc import Iterable
from ipaddress import ip_address

DEFAULT_LOG = "access_log.txt"


def analyze_logs(lines: Iterable[str]) -> tuple[set[str], dict[str, int]]:
    """Возвращает уникальные IP и число ответов 200 для каждого адреса."""
    addresses: set[str] = set()
    successful: dict[str, int] = {}
    for line in lines:
        # Разбираем только строки формата [IP] [STATUS].
        match = re.fullmatch(r"\[([^\]\s]+)\]\s+\[([1-5][0-9]{2})\]", line.strip())
        if match is None:
            continue
        raw_address, status = match.groups()
        try:
            # Разные написания одного IPv6-адреса должны считаться одним IP.
            address = str(ip_address(raw_address))
        except ValueError:
            continue

        addresses.add(address)
        # Даже если ответов 200 не было, адрес остаётся в статистике с нулём.
        successful.setdefault(address, 0)
        if status == "200":
            successful[address] += 1
    return addresses, successful


def analyze_log_file(path: str) -> tuple[set[str], dict[str, int]]:
    with open(path, encoding="utf-8") as file:
        return analyze_logs(file)


def main() -> None:
    try:
        addresses, successful = analyze_log_file(DEFAULT_LOG)
    except (OSError, UnicodeError) as error:
        raise SystemExit(f"Не удалось прочитать файл логов: {error}") from None
    print("Уникальные IP:", sorted(addresses))
    print("Ответы со статусом 200:", successful)


if __name__ == "__main__":
    main()
