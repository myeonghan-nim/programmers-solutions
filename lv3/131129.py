def solution(target):
    # dp[i] = 점수 i를 0으로 만드는 최선의 (다트 수, -싱글·불 횟수). 튜플 비교로 다트 수가 적은 쪽, 같으면 싱글·불이 많은 쪽이 작아진다. 같은 점수를 싱글과 더블·트리플로 모두 낼 수 있으면 싱글로 친다.
    # 시간 복잡도: O(target * S) (S: 한 번에 낼 수 있는 서로 다른 점수 수, 43)
    is_single = {n * k: False for n in range(1, 21) for k in (2, 3)}
    for n in list(range(1, 21)) + [50]:
        is_single[n] = True
    scores = [(score, -1 if single else 0) for score, single in is_single.items()]

    dp = [(0, 0)] + [(float("inf"), 0)] * target
    for i in range(1, target + 1):
        best = dp[i]
        for score, single in scores:
            if score <= i:
                darts, singles = dp[i - score]
                candidate = (darts + 1, singles + single)
                if candidate < best:
                    best = candidate
        dp[i] = best

    darts, singles = dp[target]
    return [darts, -singles]
