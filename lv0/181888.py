def solution(num_list, n):
    # 첫 번째 원소부터 n개 간격이므로 시작은 비워 두고 간격만 n으로 준다
    return num_list[::n]
