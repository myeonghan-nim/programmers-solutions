def solution(my_string):
    # 접미사는 시작 위치마다 하나씩 있으므로 길이만큼 만들어지고, 빈 문자열은 접미사로 세지 않는다
    # 시간 복잡도: O(n^2 log n), n은 my_string의 길이
    return sorted(my_string[i:] for i in range(len(my_string)))
