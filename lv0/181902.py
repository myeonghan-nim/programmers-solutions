import string


def solution(my_string):
    # 답의 순서가 대문자 A부터 Z, 이어서 소문자 a부터 z로 정해져 있으므로 그 순서의 52글자를 기준으로 센다
    # 시간 복잡도: O(n), n은 my_string의 길이
    return [my_string.count(ch) for ch in string.ascii_uppercase + string.ascii_lowercase]
