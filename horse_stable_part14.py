# === Stage 14: Постраничный вывод ===
# Project: HorseStable
def paginate_horses(horses, page, page_size):
    """
    Возвращает список лошадей для заданной страницы.
    horses - список объектов или кортежей (кличка, возраст, порода, статус).
    page - номер страницы (1-й индекс), page_size - размер страницы.
    """
    if page < 1:
        page = 1
    if page_size < 1:
        page_size = 1

    total = len(horses)
    total_pages = (total + page_size - 1) // page_size if total else 0

    if total_pages == 0:
        return [], 0, 0, 0

    if page > total_pages:
        page = total_pages

    start = (page - 1) * page_size
    end = start + page_size

    return horses[start:end], total, total_pages, page
