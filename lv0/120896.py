def solution(s):
    # set으로 글자 종류만 뽑아 같은 글자를 여러 번 확인하지 않게 하고, 집합은 순서가 없으므로 마지막에 정렬한다
    # 시간 복잡도: O(k * n), n은 s의 길이, k는 글자 종류 수(26 이하)
    return "".join(sorted(c for c in set(s) if s.count(c) == 1))
