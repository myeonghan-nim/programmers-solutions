def solution(num_list):
    # 가장 작은 5개를 뺀 나머지가 오름차순이어야 하므로, 정렬한 뒤 앞 5개를 건너뛰면 두 조건이 한 번에 맞는다
    return sorted(num_list)[5:]
