def sort_on(items):
    return items["num"]

def get_sorted_list(dict):
    list = []
    for key in dict:
        new_dict = {}
        new_dict["char"] = key
        new_dict["num"] = dict[key]
        list.append(new_dict)
    list.sort(reverse=True, key=sort_on)
    return list

def get_num_words(contents):
    count = len(contents.split())
    return count

def get_num_char(contents):
    dict = {}
    for char in contents.lower():
        if char not in dict:
            count = contents.lower().count(char)
            dict[char] = count
    return dict

def get_book_text(filepath):
    with open(filepath) as f:
        file_content = f.read()
    return file_content