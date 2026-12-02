def solution(my_string):
    # 모음은 a, e, i, o, u 다섯 글자로 정해져 있으므로 이 다섯에 들지 않는 글자만 남기면 된다
    return "".join(c for c in my_string if c not in "aeiou")
