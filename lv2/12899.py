def solution(n):
    # 0이 없고 자릿값이 1, 2, 4인 3진법이다. 자릿값이 0부터가 아니라 1부터 시작하므로 n에서 1을 빼고 3으로 나눈 나머지 0, 1, 2를 숫자 1, 2, 4로 바꿔 낮은 자리부터 구한다.
    # 시간 복잡도: O(log n)
    digits = []
    while n > 0:
        n, remainder = divmod(n - 1, 3)
        digits.append("124"[remainder])
    return "".join(reversed(digits))
