def solution(strs, t):
    # dp[i] = t의 앞 i글자를 만드는 데 필요한 조각의 최소 개수. 만들 수 있는 위치 i마다 i에서 시작하는 짧은 부분 문자열(조각 길이 5 이하)이 조각 집합에 있는지 확인해 다음 위치를 갱신한다.
    # 시간 복잡도: O(len(t) * L^2) (L은 조각의 최대 길이, 5 이하)
    n = len(t)
    words = set(strs)
    max_len = max(map(len, words))

    INF = float('inf')
    dp = [INF] * (n + 1)
    dp[0] = 0

    for i in range(n):
        if dp[i] == INF:
            continue

        for next_index in range(i + 1, min(i + max_len, n) + 1):
            if t[i:next_index] in words:
                dp[next_index] = min(dp[next_index], dp[i] + 1)

    return dp[n] if dp[n] != INF else -1
