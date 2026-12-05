def solution(maze):
    # 방문했던 칸으로 못 돌아가므로 "두 수레의 위치"만으로는 상태를 구분할 수 없다. 그래서 두 수레가 지나온 칸을 함께 들고 다니며 가능한 이동을 전부 시도하고(백트래킹), 그중 가장 적은 턴 수를 고른다.
    # 시간 복잡도: O(16^(rows * cols)) (턴마다 이동 조합이 최대 16가지, 턴 수는 칸 수 미만이라는 느슨한 상한이며 격자가 최대 4 x 4라 실제로는 훨씬 적다.)
    rows, cols = len(maze), len(maze[0])
    cell_of = {maze[row][col]: (row, col) for row in range(rows) for col in range(cols)}
    red_goal, blue_goal = cell_of[3], cell_of[4]

    def next_cells(cell, goal, visited):
        if cell == goal:
            return [cell]  # 도착한 수레는 그 자리에 고정된다.
        row, col = cell
        return [
            (next_row, next_col)
            for next_row, next_col in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1))
            if 0 <= next_row < rows and 0 <= next_col < cols and maze[next_row][next_col] != 5 and (next_row, next_col) not in visited
        ]

    def min_turns(red, blue, red_visited, blue_visited):
        if red == red_goal and blue == blue_goal:
            return 0
        best = float("inf")
        for next_red in next_cells(red, red_goal, red_visited):
            for next_blue in next_cells(blue, blue_goal, blue_visited):
                if next_red == next_blue or (next_red == blue and next_blue == red):
                    continue
                best = min(best, 1 + min_turns(next_red, next_blue, red_visited | {next_red}, blue_visited | {next_blue}))
        return best

    turns = min_turns(cell_of[1], cell_of[2], {cell_of[1]}, {cell_of[2]})
    return 0 if turns == float("inf") else turns
