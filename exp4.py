import heapq
import copy

class PuzzleState:
    def __init__(self, board, parent=None, move=""):
        self.board = board
        self.parent = parent
        self.move = move
        self.g = 0 if parent is None else parent.g + 1
        self.h = self.calculate_heuristic()

    def __lt__(self, other):
        return (self.g + self.h) < (other.g + other.h)

    def calculate_heuristic(self):
        distance = 0
        for i in range(3):
            for j in range(3):
                if self.board[i][j] != 0:
                    goal_row = (self.board[i][j] - 1) // 3
                    goal_col = (self.board[i][j] - 1) % 3
                    distance += abs(i - goal_row) + abs(j - goal_col)
        return distance

    def is_goal(self):
        return self.board == [[1, 2, 3],
                              [4, 5, 6],
                              [7, 8, 0]]

    def get_blank_pos(self):
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == 0:
                    return (i, j)

    def get_neighbors(self):
        neighbors = []
        row, col = self.get_blank_pos()
        moves = [(-1, 0, 'Up'), (1, 0, 'Down'), (0, -1, 'Left'), (0, 1, 'Right')]
        for dr, dc, move_name in moves:
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                new_board = copy.deepcopy(self.board)
                new_board[row][col], new_board[new_row][new_col] = new_board[new_row][new_col], new_board[row][col]
                neighbors.append(PuzzleState(new_board, self, move_name))
        return neighbors

    def print_board(self):
        for row in self.board:
            print(" ".join(str(cell) for cell in row))
        print()


def a_star(initial_state):
    open_set = []
    heapq.heappush(open_set, initial_state)
    closed_set = set()

    print("Initial state:")
    initial_state.print_board()

    while open_set:
        current_state = heapq.heappop(open_set)
        board_tuple = tuple(tuple(row) for row in current_state.board)
        if board_tuple in closed_set:
            continue
        closed_set.add(board_tuple)

        if current_state.is_goal():
            print("Final state:")
            current_state.print_board()
            print("CONCLUSION: Hence we successfully implemented A* algorithm for 8 puzzle problem")
            return current_state

        for neighbor in current_state.get_neighbors():
            heapq.heappush(open_set, neighbor)

    return None


def main():
    initial_board = [
        [1, 2, 3],
        [5, 6, 0],
        [7, 8, 4]
    ]
    initial_state = PuzzleState(initial_board)
    solution = a_star(initial_state)
    if not solution:
        print("No solution found.")


if __name__ == "__main__":
    main()
