def solution(my_string, s, e):
    # 인덱스 e도 뒤집는 범위에 들어가므로 가운데 조각은 e + 1까지 자른다
    return my_string[:s] + my_string[s : e + 1][::-1] + my_string[e + 1 :]
