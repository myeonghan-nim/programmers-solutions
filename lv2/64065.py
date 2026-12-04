import re
from collections import Counter


def solution(s):
    # 튜플의 k번째 원소는 원소가 k개인 집합부터 가장 큰 집합까지 모두 들어 있으므로, 앞쪽 원소일수록 s에 더 많이 나온다.
    # 그래서 집합을 따로 나누지 않고 숫자마다 나온 횟수만 세어, 많이 나온 순서로 늘어놓으면 튜플이 된다.
    # 시간 복잡도: O(len(s) + n log n) (n은 튜플의 원소 수)
    counts = Counter(re.findall(r"\d+", s))
    return [int(number) for number, _ in counts.most_common()]
