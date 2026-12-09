def solution(arr, delete_list):
    # 남은 원소의 순서를 지켜야 하므로 집합의 차집합을 쓰지 않고 arr를 앞에서부터 걸러 내되, 지울 값 확인은 집합으로 한다
    # 시간 복잡도: O(n + m), n과 m은 arr과 delete_list의 길이
    deleted = set(delete_list)
    return [x for x in arr if x not in deleted]
