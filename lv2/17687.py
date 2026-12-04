DIGITS = "0123456789ABCDEF"


def to_base(number, base):
    if number == 0:
        return "0"
    digits = []
    while number:
        number, remainder = divmod(number, base)
        digits.append(DIGITS[remainder])
    # 나머지는 낮은 자리부터 나오므로 뒤집어야 읽는 순서가 된다.
    return "".join(reversed(digits))


def solution(n, t, m, p):
    # 0부터 차례로 n진수로 바꿔 이어 붙이면 모두가 말하는 글자열이 된다. 튜브가 t번 말하려면 m명이 t바퀴 돌아야 하므로 t * m글자까지만 만들고, 그중 p번째부터 m칸 간격으로 뽑는다.
    # 시간 복잡도: O(t * m)
    needed = t * m
    spoken = []
    number = 0
    while len(spoken) < needed:
        spoken.extend(to_base(number, n))
        number += 1
    return "".join(spoken[p - 1 : needed : m])
