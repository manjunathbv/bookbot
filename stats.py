def count_words(text):
    words = text.split()
    num_words = len(words)
    print(f"Found {num_words} total words")

def count_characters(text):
    num_characters = {}
    for char in text:
        num_characters[char.lower()] = num_characters.get(char.lower(), 0) + 1
    return num_characters

def sort_characters(character_counts):
    sorted_list = []
    for char, count in character_counts.items():
        if char.isalpha():  # Only include alphabetic characters
            sorted_list.append({"char":char, "num":count})
    sorted_list.sort(key=lambda x: x["num"], reverse=True)
    return sorted_list
    # return dict(sorted(character_counts.items(), key=lambda item: item[1], reverse=True))