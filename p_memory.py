import random
import numpy as np


# sqrt(NUMBER_OF_WORDS*2) => the size of the matrix
NUMBER_OF_WORDS = 2


def retreive_words(file_name):
    """
    read the word file and gets number of words, return it as a list
    """
    with open(file_name, "r", encoding="utf-8") as f:
        words = [line.strip() for line in f]

    random_words = random.sample(words, NUMBER_OF_WORDS)

    return random_words


def make_matrix(word_list):
    longest_string_length = len(max(word_list, key=len))
    words_list_extend = word_list * 2
    # random the order of the words
    random.shuffle(words_list_extend)
    size = np.sqrt(len(word_list) * 2).astype(int)

    matrix = []
    index = 0

    for _ in range(size):
        row = []
        for _ in range(size):
            row.append(words_list_extend[index])
            index += 1
        matrix.append(row)

    return matrix, longest_string_length


def show_matrix(revealed, matrix, longest_string_length):
    """

    """
    size = len(matrix[0])

    print(" "*3, end="")
    for col in range(size):
        print(col+1, end=" " * longest_string_length)
    print()
    for row in range(size):
        print(chr(ord("A") + row), end=" ")
        for col in range(size):
            if (row, col) in revealed:
                print(matrix[row][col], end=" ")
            else:
                print("-" * longest_string_length, end=" ")
        print()


def get_letter_plus_int_input(prompt):
    correct = False

    while not correct:
        user_input = input(prompt)
        letter = user_input[0]
        number = user_input[1:]
        number_max = np.sqrt(NUMBER_OF_WORDS * 2).astype(int)
        if not letter.isalpha():
            print("Letter first")
            continue
        try:
            int(number)
        except ValueError:
            print("There must be a number after the letter.")
            continue
        letter_to_number = ord(letter.lower())-96 - 1
        number = int(number) - 1
        if not (0 <= number < number_max and 0 <= letter_to_number < number_max):
            print("Cell does not exist.")
            continue

        cell = (letter_to_number, number)

        return cell


def main():
    word_list = retreive_words("memory.txt")
    matrix, lsl = make_matrix(word_list)

    # a master set to track all the found pairs, and it won't save dups
    cell_tracking = set()

    # Initial matrix presentation
    show_matrix(cell_tracking, matrix, lsl)
    # have a while loop, reset the cell pairs we are looking at after every second times
    # if they dont exist in the master set, add it. Otherwise not.
    while len(cell_tracking) < NUMBER_OF_WORDS*2:
        cell_pair = []
        cell_word_pair = []
        # 2 is for each word pair
        for _ in range(2):
            while True:
                cell = get_letter_plus_int_input("Choose a cell: ")
                if cell in cell_pair:
                    print("You already chose that cell.")
                    continue
                if cell in cell_tracking:
                    print("That cell is already matched.")
                    continue
                break
            cell_pair.append(cell)
            show_matrix(set(cell_pair) | cell_tracking, matrix, lsl)

            cell_word_pair.append(matrix[cell[0]][cell[1]])
        # if the 2 cells contain identical words, add it
        if cell_word_pair[0] == cell_word_pair[1]:
            cell_tracking.add(cell_pair[0])
            cell_tracking.add(cell_pair[1])
            print("Match")
        # else do thing
        else:
            print("No match.")
            print("-------------------------------------")
        print(f"You've discovered {len(cell_tracking)//2} pairs.")

    print("You win!")


if __name__ == "__main__":
    main()
