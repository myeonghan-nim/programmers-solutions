from math import gcd


def solution(w, h):
    # 대각선은 세로 격자선 w - 1개와 가로 격자선 h - 1개를 넘을 때마다 새 칸으로 들어가므로, 첫 칸까지 더하면 1 + (w - 1) + (h - 1)칸을 지난다.
    # 다만 격자점을 지날 때는 두 선을 한꺼번에 넘어 새 칸이 하나만 늘고, 그런 점이 양 끝을 빼고 gcd(w, h) - 1개다. 그래서 못 쓰는 칸은 w + h - gcd(w, h)개다.
    # 시간 복잡도: O(log(min(w, h))) (최대공약수 계산)
    return w * h - (w + h - gcd(w, h))
