import random
import tkinter as tk

NUMBER_OF_WORDS = 8


def retrieve_words(file_name):
    with open(file_name, "r", encoding="utf-8") as f:
        words = [line.strip() for line in f]

    return random.sample(words, NUMBER_OF_WORDS)


def make_matrix(word_list):
    words = word_list * 2
    random.shuffle(words)

    size = int((len(word_list) * 2) ** 0.5)

    matrix = []
    index = 0

    for _ in range(size):
        row = []
        for _ in range(size):
            row.append(words[index])
            index += 1
        matrix.append(row)

    return matrix


class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Game")

        word_list = retrieve_words("memory.txt")
        self.matrix = make_matrix(word_list)
        self.size = len(self.matrix)

        self.matched_cells = set()
        self.current_pair = []
        self.buttons = []

        self.status = tk.Label(root, text="Choose two cells")
        self.status.pack()

        self.board = tk.Frame(root)
        self.board.pack()

        self.create_buttons()

    def create_buttons(self):
        for row in range(self.size):
            button_row = []

            for col in range(self.size):
                btn = tk.Button(
                    self.board,
                    text="---",
                    width=10,
                    height=3,
                    command=lambda r=row, c=col: self.choose_cell(r, c)
                )
                btn.grid(row=row, column=col, padx=3, pady=3)
                button_row.append(btn)

            self.buttons.append(button_row)

    def choose_cell(self, row, col):
        cell = (row, col)

        if cell in self.matched_cells:
            self.status.config(text="That cell is already matched.")
            return

        if cell in self.current_pair:
            self.status.config(text="You already chose that cell.")
            return

        self.current_pair.append(cell)
        self.buttons[row][col].config(text=self.matrix[row][col])

        if len(self.current_pair) == 2:
            self.root.after(800, self.check_pair)

    def check_pair(self):
        cell1, cell2 = self.current_pair

        word1 = self.matrix[cell1[0]][cell1[1]]
        word2 = self.matrix[cell2[0]][cell2[1]]

        if word1 == word2:
            self.matched_cells.add(cell1)
            self.matched_cells.add(cell2)
            self.status.config(
                text=f"Match! Found {len(self.matched_cells) // 2} pairs."
            )
        else:
            self.buttons[cell1[0]][cell1[1]].config(text="---")
            self.buttons[cell2[0]][cell2[1]].config(text="---")
            self.status.config(text="No match. Try again.")

        self.current_pair = []

        if len(self.matched_cells) == NUMBER_OF_WORDS * 2:
            self.status.config(text="You win!")


def main():
    root = tk.Tk()
    MemoryGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()