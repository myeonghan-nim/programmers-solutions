def solution(strlist):
    # 답의 i번째가 strlist의 i번째 문자열 길이여야 하므로 순서를 바꾸지 않고 차례로 길이를 잰다
    # 시간 복잡도: O(n), n은 strlist의 길이
    return [len(s) for s in strlist]
