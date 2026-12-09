def solution(num_list, n):
    # 답이 참/거짓이 아닌 1과 0이어야 하므로 in의 결과를 int로 바꾼다(True는 1, False는 0)
    # 시간 복잡도: O(n), n은 num_list의 길이
    return int(n in num_list)
