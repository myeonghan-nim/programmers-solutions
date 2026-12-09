def solution(start_num, end_num):
    # range의 끝은 포함되지 않으므로 end_num까지 담으려면 끝을 end_num + 1로 준다
    # 시간 복잡도: O(end_num - start_num)
    return list(range(start_num, end_num + 1))
