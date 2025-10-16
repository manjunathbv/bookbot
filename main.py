import sys
from stats import count_words, count_characters, sort_characters

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    count_words(file_contents)
    report = sort_characters(count_characters(file_contents))
    for item in report:
        print(f"{item['char']}: {item['num']}")
    
def main():
    args=sys.argv
    if len(args) <= 1:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = args[1]
    get_book_text(book_path) #"books/frankenstein.txt")
    
main()