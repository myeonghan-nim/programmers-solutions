def solution(my_string):
    # x가 맨 앞이나 맨 끝에 있거나 연달아 나오면 split 결과에 빈 문자열이 섞이므로 걸러 낸 뒤 정렬한다
    return sorted(s for s in my_string.split("x") if s)
