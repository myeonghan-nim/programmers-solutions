def solution(my_string, n):
    # 문자열 전체가 아니라 글자마다 n번씩 반복해야 하므로 글자 단위로 늘린 뒤 이어 붙인다
    return "".join(c * n for c in my_string)
