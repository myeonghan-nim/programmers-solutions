def solution(my_string):
    # 연속한 숫자도 한 자리씩 따로 세는 문제라 글자 단위로 골라 정수로 바꾼다
    return sorted(int(c) for c in my_string if c.isdigit())
