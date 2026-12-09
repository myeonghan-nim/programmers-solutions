from bisect import bisect_right


def solution(score):
    # 평균 비교는 두 점수의 합 비교와 같으므로, 각 학생의 등수는 자기보다 합이 큰 학생 수에 1을 더한 값이다. 합을 정렬해 두면 그 수를 이분 탐색으로 센다
    # 시간 복잡도: O(n log n), n은 score의 길이
    totals = [sum(s) for s in score]
    ascending = sorted(totals)
    return [1 + len(totals) - bisect_right(ascending, total) for total in totals]
