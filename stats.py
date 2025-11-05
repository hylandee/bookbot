def words(a_string):
    return len(a_string.split())


def char_counts(a_string):
    char_to_count = {}
    for it in a_string.lower():
        if it in char_to_count:
            char_to_count[it] = char_to_count[it] + 1
        else:
            char_to_count[it] = 1
    return char_to_count


def sort_my_dict(my_dict):
    new_dicts = []
    for key, value in my_dict.items():
        new_dicts.append({"char": key, "num": value})
    new_dicts.sort(reverse=True, key=get_dict_num)
    return new_dicts


def get_dict_num(my_dict):
    return my_dict["num"]
