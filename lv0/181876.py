def solution(my_string):
    # lower는 알파벳이 아닌 글자나 이미 소문자인 글자는 건드리지 않으므로 글자 종류를 가려낼 필요가 없다
    return my_string.lower()
