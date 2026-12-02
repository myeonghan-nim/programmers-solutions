from math import isqrt


def solution(n, k):
    # n을 k진수 문자열로 바꾸고 "0"을 기준으로 자르면, 잘린 조각 하나하나가 문제의 네 형태(0P0, P0, 0P, P)에 들어갈 수 있는 P 후보다. 각 조각을 10진수로 읽어 소수인지 센다.
    # 시간 복잡도: O(log n * sqrt(M)) (조각은 많아야 자릿수만큼이고, M은 조각을 10진수로 읽은 값의 최댓값)
    digits = ""
    while n:
        n, remainder = divmod(n, k)
        digits = str(remainder) + digits

    def is_prime(number):
        # 약수는 제곱근을 기준으로 짝을 이루므로 제곱근까지만 나눠 보면 된다. 3진수 13자리가 10진수로는 1조를 넘어서 이 범위 제한이 꼭 필요하다
        return number > 1 and all(number % divisor for divisor in range(2, isqrt(number) + 1))

    # 0이 연달아 나오면 빈 조각이 생기므로 걸러 낸다
    return sum(is_prime(int(piece)) for piece in digits.split("0") if piece)
