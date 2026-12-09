def solution(num_list, n):
    # n번째 원소의 인덱스는 n - 1이고 슬라이스 끝은 포함되지 않으므로 [:n]이 정확히 n번째까지다
    # 시간 복잡도: O(n)
    return num_list[:n]
