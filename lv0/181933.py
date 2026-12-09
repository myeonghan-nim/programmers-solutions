def solution(a, b, flag):
    # flag가 참/거짓 값으로 들어오므로 == True와 비교하지 않고 조건으로 바로 쓴다
    # 시간 복잡도: O(1)
    return a + b if flag else a - b
