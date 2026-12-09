from collections import Counter


def solution(str_arr):
    # 문자열 내용과 상관없이 길이만 같으면 같은 그룹이므로 길이를 키로 삼아 개수를 센다
    # 시간 복잡도: O(n), n은 str_arr의 길이
    return max(Counter(len(s) for s in str_arr).values())
