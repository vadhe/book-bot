

def get_num_words(text: str) -> int:
    return len(text.split())

def dic_books(text: str) -> dict[str,int]:
    lower_text = text.lower()
    result: dict[str, int] = {}
    for char in lower_text:
        if char in result:
            result[char] +=1
        else:
           result[char] = 1
    return result
def sort_on(param: tuple[str, int]) -> int:
    return param[1]

def chars_dict_to_sorted_list(params: dict[str, int]) -> list[tuple[str, int]] :
    re : list[tuple[str, int]] = []
    for  key, value in params.items() :
       re.append((key, value))
    return sorted(re, reverse=True, key=sort_on)
