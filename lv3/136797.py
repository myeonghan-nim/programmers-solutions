def solution(numbers):
    # dp[(a, b)] = 두 엄지가 a, b 위에 있을 때까지의 최소 가중치. 어느 손이 어디 있는지는 비용에 영향이 없으므로 a < b로 정렬해 상태 수를 45개로 줄인다. 누를 숫자 위에 손가락이 있으면 그 손가락으로만 누른다.
    # 시간 복잡도: O(len(numbers) * 45)
    position = {str(d): ((d - 1) // 3, (d - 1) % 3) for d in range(1, 10)}
    position["0"] = (3, 1)

    cost = {}
    for x, (r1, c1) in position.items():
        for y, (r2, c2) in position.items():
            dr, dc = abs(r1 - r2), abs(c1 - c2)
            # 대각선으로 min(dr, dc)칸, 남은 거리는 상하좌우로 간다
            cost[x, y] = 1 if x == y else 3 * min(dr, dc) + 2 * (max(dr, dc) - min(dr, dc))

    dp = {("4", "6"): 0}
    for digit in numbers:
        next_dp = {}
        for (a, b), total in dp.items():
            if digit in (a, b):
                candidates = [((a, b), total + 1)]
            else:
                candidates = [(tuple(sorted((digit, b))), total + cost[a, digit]), (tuple(sorted((a, digit))), total + cost[b, digit])]
            for state, value in candidates:
                if value < next_dp.get(state, float("inf")):
                    next_dp[state] = value
        dp = next_dp

    return min(dp.values())
