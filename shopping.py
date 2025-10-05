from typing import List


def remember_the_milk(shopping_list: List[str]) -> List[str]:
    if not shopping_list:
        return shopping_list
    if 'milk' not in shopping_list:
        shopping_list.append('milk')
    return shopping_list


def clean_list(shopping_list: List[str]) -> List[str]:
    if not shopping_list:
        return []
    trimmed_items = [str(item).strip() for item in shopping_list]
    has_milk = any(item.strip().lower() == 'milk' for item in shopping_list)
    if not has_milk:
        trimmed_items.append('milk')
    result: List[str] = []
    for idx, item in enumerate(trimmed_items, start=1):
        normalized = item.capitalize() if item else ''
        result.append(f"{idx}/ {normalized}")
    return result
