def count_words(file_contents):
    count = len(file_contents.split())
    return f"Found {count} total words"

def character_count(file_contents):
    char_counts = {}
    for char in file_contents.lower():
        char_counts[char] = char_counts.get(char, 0) + 1

    return char_counts

def sort_dict(d):
    return d["num"]

def chars_dict_to_sorted_list(character_dict):
    sorted_list = []
    for chars in character_dict:
        sorted_list.append({"char": chars, "num": character_dict[chars]})
    sorted_list.sort(reverse=True, key=sort_dict)
    return sorted_list
