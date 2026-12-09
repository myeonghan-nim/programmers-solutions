def solution(my_string, n):
    # 음수 인덱스는 뒤에서부터 세므로 길이를 구하지 않고도 뒤의 n글자를 가리킨다. n이 1 이상이라 [-0:]이 전체가 되는 경우는 생기지 않는다
    # 시간 복잡도: O(n)
    return my_string[-n:]
