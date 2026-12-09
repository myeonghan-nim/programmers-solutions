def solution(s1, s2):
    # 두 배열 모두 중복 원소가 없으므로 집합으로 바꿔도 개수가 달라지지 않고, 교집합의 크기가 곧 같은 원소의 개수다
    # 시간 복잡도: O(n + m), n과 m은 s1과 s2의 길이
    return len(set(s1) & set(s2))
