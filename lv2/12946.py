def solution(n):
    # 가장 큰 원판을 옮기려면 그 위의 n - 1개가 모두 남는 기둥에 가 있어야 한다. 그래서 n - 1개를 남는 기둥으로 옮기고, 가장 큰 원판을 목적지로 옮긴 뒤, n - 1개를 다시 목적지로 옮기는 일을 재귀로 되풀이한다.
    # 시간 복잡도: O(2^n)
    moves = []

    def move(count, start, end, spare):
        if count == 0:
            return
        move(count - 1, start, spare, end)
        moves.append([start, end])
        move(count - 1, spare, end, start)

    move(n, 1, 3, 2)
    return moves
