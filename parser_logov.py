from collections import defaultdict


def parse_log_line(line):
    """Возвращает (IP, путь, статус, размер) либо None для некорректной строки."""
    ip, separator, rest = line.partition(" -- [")
    if not separator:
        return None

    # Пропускаем дату в квадратных скобках.
    _, separator, rest = rest.partition("] ")
    if not separator:
        return None

    # Извлекаем запрос в кавычках.
    _, separator, rest = rest.partition('"')
    if not separator:
        return None
    request, separator, rest = rest.partition('"')
    if not separator:
        return None

    request_parts = request.split()
    if len(request_parts) < 2:
        return None
    path = request_parts[1]

    fields = rest.split()
    if len(fields) < 2:
        return None

    try:
        status = fields[0]
        size = int(fields[1])
    except ValueError:
        return None

    return ip, path, status, size


def analyze_log(file_path):
    ip_counts = defaultdict(int)
    status_counts = defaultdict(int)
    path_counts = defaultdict(int)
    total_size = 0
    total_requests = 0

    # Читаем файл построчно, не загружая его целиком в память.
    with open(file_path, "r", encoding="utf-8") as log_file:
        for line in log_file:
            parsed = parse_log_line(line)
            if parsed is None:
                continue

            ip, path, status, size = parsed
            ip_counts[ip] += 1
            status_counts[status] += 1
            path_counts[path] += 1
            total_size += size
            total_requests += 1

    if total_requests == 0:
        print("Подходящие записи не найдены.")
        return

    print("Топ-5 IP-адресов:")
    for ip, count in sorted(ip_counts.items(), key=lambda item: item[1], reverse=True)[:5]:
        percentage = count / total_requests * 100
        print(f"{ip} — {count} запросов ({percentage:.1f}%)")

    print("\nСтатус-коды:")
    for status, count in sorted(status_counts.items(), key=lambda item: item[1], reverse=True):
        percentage = count / total_requests * 100
        print(f"{status} — {count} запросов ({percentage:.1f}%)")

    print("\nТоп-3 популярных пути:")
    for path, count in sorted(path_counts.items(), key=lambda item: item[1], reverse=True)[:3]:
        print(f"{path} — {count} запросов")

    print(f"\nОбщий размер ответа: {total_size} байт")


if __name__ == "__main__":
    analyze_log("logs.txt")
