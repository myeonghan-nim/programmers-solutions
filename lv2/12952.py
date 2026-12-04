def solution(n):
    # 퀸은 한 행에 하나만 놓을 수 있으므로 위 행부터 한 행에 하나씩 놓아 보고, 이미 놓인 퀸과 열이나 대각선이 겹치는 칸은 건너뛴다. 끝 행까지 다 놓으면 배치 하나를 센다.
    # 같은 ↙ 대각선 위의 칸은 row + col이 같고, 같은 ↘ 대각선 위의 칸은 row - col이 같아서 이 값으로 대각선마다 사용 여부를 기록해 둔다.
    # 시간 복잡도: O(n!)
    column_used = [False] * n
    anti_diagonal_used = [False] * (2 * n - 1)
    main_diagonal_used = [False] * (2 * n - 1)

    def count_placements(row):
        if row == n:
            return 1
        count = 0
        for col in range(n):
            anti = row + col
            main = row - col + n - 1  # row - col은 음수가 될 수 있어 n - 1을 더해 인덱스로 쓴다.
            if column_used[col] or anti_diagonal_used[anti] or main_diagonal_used[main]:
                continue
            column_used[col] = anti_diagonal_used[anti] = main_diagonal_used[main] = True
            count += count_placements(row + 1)
            column_used[col] = anti_diagonal_used[anti] = main_diagonal_used[main] = False
        return count

    return count_placements(0)
