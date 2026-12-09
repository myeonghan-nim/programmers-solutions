def solution(my_string, n):
    # 슬라이스 끝은 포함되지 않아 [:n]은 인덱스 0부터 n - 1까지, 곧 앞의 n글자다
    # 시간 복잡도: O(n)
    return my_string[:n]
