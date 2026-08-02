import tkinter as tk
from tkinter import messagebox
from solver import solve_sudoku

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver")
        self.entries = [[None for _ in range(9)] for _ in range(9)]
        
        self.create_grid()
        self.create_buttons()

    def create_grid(self):
        frame = tk.Frame(self.root, bg="black", bd=2)
        frame.pack(padx=10, pady=10)

        for i in range(9):
            for j in range(9):
                entry = tk.Entry(frame, width=3, font=('Arial', 18), justify='center')
                pad_top = 2 if i % 3 == 0 and i != 0 else 0
                pad_left = 2 if j % 3 == 0 and j != 0 else 0
                
                entry.grid(row=i, column=j, padx=(pad_left, 0), pady=(pad_top, 0), ipady=5)
                self.entries[i][j] = entry

    def create_buttons(self):
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        solve_btn = tk.Button(btn_frame, text="Solve", font=('Arial', 12), command=self.solve)
        solve_btn.pack(side=tk.LEFT, padx=5)

        clear_btn = tk.Button(btn_frame, text="Clear", font=('Arial', 12), command=self.clear)
        clear_btn.pack(side=tk.LEFT, padx=5)

    def get_board(self):
        board = []
        for i in range(9):
            row = []
            for j in range(9):
                val = self.entries[i][j].get()
                if val.isdigit() and 1 <= int(val) <= 9:
                    row.append(int(val))
                elif val == "":
                    row.append(0)
                else:
                    return None
            board.append(row)
        return board

    def solve(self):
        board = self.get_board()
        if board is None:
            messagebox.showerror("Error", "Invalid input! Use digits 1-9.")
            return

        if solve_sudoku(board):
            for i in range(9):
                for j in range(9):
                    self.entries[i][j].delete(0, tk.END)
                    self.entries[i][j].insert(0, str(board[i][j]))
        else:
            messagebox.showinfo("Result", "No solution exists for this Sudoku.")

    def clear(self):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()