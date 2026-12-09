from collections import Counter


def solution(s):
    # 글자별 등장 횟수를 한 번에 세어 한 번만 나온 글자를 고르고, Counter는 정렬된 순서가 아니므로 마지막에 정렬한다
    # 시간 복잡도: O(n + k log k), n은 s의 길이, k는 글자 종류 수
    return "".join(sorted(c for c, count in Counter(s).items() if count == 1))
