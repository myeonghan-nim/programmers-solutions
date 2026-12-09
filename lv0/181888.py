def solution(num_list, n):
    # 첫 번째 원소부터 n개 간격이므로 시작은 비워 두고 간격만 n으로 준다
    # 시간 복잡도: O(m / n), m은 num_list의 길이
    return num_list[::n]
