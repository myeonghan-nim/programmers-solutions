def solution(num_list):
    # 가장 작은 5개를 오름차순으로 담아야 하므로 정렬한 결과의 앞 5개가 그대로 답이다
    return sorted(num_list)[:5]
