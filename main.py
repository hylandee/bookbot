from stats import words, char_counts, sort_my_dict
import sys


def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()


def report(book):
    it = "============ BOOKBOT ============\n"
    it += "Analyzing book found at books/frankenstein.txt...\n"
    it += "----------- Word Count ----------\n"
    the_words = words(book)
    it += f"Found {the_words} total words\n"
    it += f"--------- Character Count -------\n"
    counts = char_counts(book)
    for a_dict in sort_my_dict(counts):
        if not a_dict["char"].isalpha():
            continue
        it += f"{a_dict["char"]}: {a_dict["num"]}\n"
    it += "============= END ==============="
    return it


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book = get_book_text(sys.argv[1])
    print(report(book))


main()
