def solution(board, aloc, bloc):
    # 미니맥스 완전 탐색. play(내 위치, 상대 위치)는 지금 움직일 사람이 이기는지와 남은 이동 횟수를 돌려준다. 이길 수 있으면 이기는 수 가운데 가장 짧은 것을, 질 수밖에 없으면 가장 긴 것을 고른다.
    # 시간 복잡도: O(4^(R*C)) (보드가 5x5 이하라 발판이 빠르게 사라져 실제 탐색량은 작다)
    rows, cols = len(board), len(board[0])

    def play(me, other):
        r, c = me
        if not board[r][c]:  # 상대가 내 발판을 밟고 떠나 이미 사라졌다
            return False, 0

        win_moves = []
        lose_moves = []
        board[r][c] = 0
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc]:
                opponent_wins, moves = play(other, (nr, nc))
                (lose_moves if opponent_wins else win_moves).append(moves + 1)
        board[r][c] = 1

        if win_moves:
            return True, min(win_moves)
        return False, max(lose_moves, default=0)

    return play(tuple(aloc), tuple(bloc))[1]
