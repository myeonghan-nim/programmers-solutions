def solution(x, y, n):
    # 세 연산 모두 값을 키우기만 하므로, 작은 값부터 차례로 보면 어떤 값에 도착했을 때 그 값의 최소 횟수는 이미 확정되어 있다. 그래서 x부터 y까지 올라가며 각 값에서 갈 수 있는 세 값의 횟수를 갱신한다
    # 시간 복잡도: O(y - x)
    steps = [-1] * (y + 1)  # -1은 아직 만들 수 없는 값이라는 뜻이다
    steps[x] = 0
    for value in range(x, y):
        if steps[value] == -1:
            continue
        for next_value in (value + n, value * 2, value * 3):
            if next_value <= y and (steps[next_value] == -1 or steps[next_value] > steps[value] + 1):
                steps[next_value] = steps[value] + 1
    return steps[y]
