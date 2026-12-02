def solution(str_list, ex):
    # ex와 같은 문자열이 아니라 ex를 일부로 포함하기만 해도 빼야 하므로 == 대신 in으로 확인한다
    return "".join(s for s in str_list if ex not in s)
