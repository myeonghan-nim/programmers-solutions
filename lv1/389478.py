def solution(n, w, num):
    # 상자를 쌓는 규칙 그대로 각 열(세로줄)에 상자를 쌓아 보고, num 상자가 있는 열의 맨 위에서부터 num까지 세면 꺼내야 하는 개수다
    # 시간 복잡도: O(n)
    columns = [[] for _ in range(w)]  # 열마다 아래부터 쌓인 상자 번호(0부터 셈)
    for i in range(n):
        if (i // w) % 2:  # i // w 는 층 번호. 홀수 층은 오른쪽에서 왼쪽으로 놓는다
            columns[w - 1 - (i % w)].append(i)
        else:
            columns[i % w].append(i)

    for column in columns:
        if num - 1 in column:
            return len(column) - column.index(num - 1)
