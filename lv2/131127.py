from collections import Counter


def solution(want, number, discount):
    # 원하는 수량의 합이 정확히 10개라서, 열흘 동안 할인하는 제품의 종류별 개수가 원하는 목록과 완전히 같아야만 모두 살 수 있다. 가입할 수 있는 날마다 그날부터 열흘 구간을 세어 비교한다.
    # 시간 복잡도: O(n) (n은 discount의 길이. 구간 길이가 10으로 고정이라 구간 하나를 세는 비용은 상수다)
    wanted = Counter(dict(zip(want, number)))
    return sum(Counter(discount[start : start + 10]) == wanted for start in range(len(discount) - 9))
