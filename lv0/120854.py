def solution(strlist):
    # 답의 i번째가 strlist의 i번째 문자열 길이여야 하므로 순서를 바꾸지 않고 차례로 길이를 잰다
    return [len(s) for s in strlist]
