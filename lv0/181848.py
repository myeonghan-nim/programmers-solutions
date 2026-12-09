def solution(n_str):
    # 문자열 "10"과 수 10은 다른 값이라 그대로 돌려주면 틀리므로 int로 바꿔 돌려준다
    # 시간 복잡도: O(n), n은 n_str의 길이
    return int(n_str)
