def solution(start_num, end_num):
    # range의 끝은 포함되지 않으므로 end_num까지 담으려면 한 칸 더 내려간 end_num - 1을 끝으로 준다
    # 시간 복잡도: O(start_num - end_num)
    return list(range(start_num, end_num - 1, -1))
