import sys

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    book_path = sys.argv[1]


def get_book_text(filepath):
    with open(filepath) as f:
        contents = f.read()
    return contents

from stats import total_words
from stats import total_characters
from stats import sorted_list

def main():
    print("============ BOOKBOT ============")
    text = get_book_text(book_path)
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    words = total_words(text)
    print(f"Found {words} total words")
    print("--------- Character Count -------")
    characters = total_characters(text)
    sorted = sorted_list(characters)
    for x in sorted:
        ch = x["char"]
        num = x["num"]
        if ch.isalpha():
            print (f"{ch}: {num}")
    print("============= END ===============")

main()