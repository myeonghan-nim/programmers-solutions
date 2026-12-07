def solution(alp, cop, problems):
    # dp[a][c] = 알고력 a, 코딩력 c에 도달하는 최단 시간. 목표는 모든 문제의 요구치 최댓값이고, 그 이상 오른 값은 목표로 잘라 같은 상태로 본다. 능력치는 줄지 않으므로 작은 상태부터 앞으로 퍼뜨리면 된다.
    # 시간 복잡도: O(A * C * P) (A, C: 목표 알고력·코딩력, P: 문제 수)
    target_alp = max(p[0] for p in problems)
    target_cop = max(p[1] for p in problems)
    alp = min(alp, target_alp)  # 처음부터 목표를 넘는 경우
    cop = min(cop, target_cop)

    INF = float("inf")
    dp = [[INF] * (target_cop + 1) for _ in range(target_alp + 1)]
    dp[alp][cop] = 0

    for a in range(alp, target_alp + 1):
        for c in range(cop, target_cop + 1):
            time = dp[a][c]
            if a < target_alp:
                dp[a + 1][c] = min(dp[a + 1][c], time + 1)
            if c < target_cop:
                dp[a][c + 1] = min(dp[a][c + 1], time + 1)
            for alp_req, cop_req, alp_rwd, cop_rwd, cost in problems:
                if a >= alp_req and c >= cop_req:
                    na = min(target_alp, a + alp_rwd)
                    nc = min(target_cop, c + cop_rwd)
                    dp[na][nc] = min(dp[na][nc], time + cost)

    return dp[target_alp][target_cop]
