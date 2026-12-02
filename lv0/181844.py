def solution(arr, delete_list):
    # 남은 원소의 순서를 지켜야 하므로 집합의 차집합을 쓰지 않고 arr를 앞에서부터 걸러 낸다
    return [x for x in arr if x not in delete_list]
