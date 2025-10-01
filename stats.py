def total_words(text):
    list_of_words = text.split()
    number_of_words = len(list_of_words)
    return number_of_words

def total_characters(text):
    lowered_case_text = text.lower()
    list_of_characters = list(lowered_case_text)
    filtered_list = {}
    for x in list_of_characters:
        if x not in filtered_list:
            filtered_list[x] = 1
        else:
            filtered_list[x] += 1

    return filtered_list

def sort_on(items):
   return items["num"]

def sorted_list(counts):
    sorted_list = []
    tuples= counts.items()
    for x, y in tuples:
        small_dict = {"char": x, "num": y}
        sorted_list.append(small_dict)
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list

