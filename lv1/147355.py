def solution(t, p):
    # 길이가 같은 숫자 문자열끼리 비교하므로 시작 위치는 len(t) - len(p)까지만 가능하고, 수로 바꿔 비교한 결과(True는 1)를 그대로 더한다
    # 시간 복잡도: O(T × P) (T: t의 길이, P: p의 길이)
    return sum(int(t[i : i + len(p)]) <= int(p) for i in range(len(t) - len(p) + 1))
