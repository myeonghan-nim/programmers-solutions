from itertools import accumulate


def solution(p):
    # 문제에 적힌 변환 과정을 그대로 재귀로 옮긴다. u는 더 이상 분리할 수 없는 균형잡힌 문자열이므로, 앞에서부터 "("는 +1, ")"는 -1로 더해 갈 때 합이 처음으로 0이 되는 곳까지다.
    # 그런 u는 중간에 합이 0이 되는 곳이 없어서, "("로 시작하면 합이 끝까지 양수인 올바른 괄호 문자열이고 ")"로 시작하면 아니다.
    # 시간 복잡도: O(n^2) (n은 p의 길이, 재귀 최대 n / 2번마다 문자열을 훑고 자르는 데 O(n))
    if not p:
        return ""
    balances = accumulate(1 if bracket == "(" else -1 for bracket in p)
    u_length = list(balances).index(0) + 1
    u, v = p[:u_length], p[u_length:]
    if u[0] == "(":
        return u + solution(v)
    flipped = "".join("(" if bracket == ")" else ")" for bracket in u[1:-1])
    return "(" + solution(v) + ")" + flipped
