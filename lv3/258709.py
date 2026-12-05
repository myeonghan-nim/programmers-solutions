from bisect import bisect_left
from itertools import combinations, product


def solution(dice):
    # A가 가져갈 주사위 조합마다 A와 B가 낼 수 있는 점수 합을 모두 구한다. B의 합을 정렬해 두면 A의 합마다 그보다 작은 B의 합이 몇 개인지 이분 탐색으로 셀 수 있고, 그 총합이 A가 이기는 경우의 수다.
    # 시간 복잡도: O(C(n, n/2) * 6^(n/2) * n)
    n = len(dice)

    def count_wins(picks):
        my_totals = [sum(faces) for faces in product(*(dice[i] for i in picks))]
        opponent_totals = sorted(sum(faces) for faces in product(*(dice[i] for i in range(n) if i not in picks)))
        return sum(bisect_left(opponent_totals, total) for total in my_totals)

    return [i + 1 for i in max(combinations(range(n), n // 2), key=count_wins)]
