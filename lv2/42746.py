from functools import cmp_to_key


def solution(numbers):
    # 두 수 a, b만 놓고 보면 a+b(이어 붙인 것)가 b+a보다 클 때 a를 앞에 두는 쪽이 이득이다. 이 기준으로 전체를 정렬해 이어 붙이면 가장 큰 수가 된다.
    # 숫자 크기나 문자열 사전 순으로 내림차순 정렬하면 안 된다. 3과 30은 330이 303보다 크므로 3이 앞이어야 하는데, 두 기준 모두 30을 앞에 둔다.
    # 시간 복잡도: O(N log N)
    pieces = sorted(map(str, numbers), key=cmp_to_key(lambda a, b: int(b + a) - int(a + b)))
    # 맨 앞(가장 앞에 둘 수)이 0이면 전부 0이라 "000"이 아니라 "0"이 답이다.
    return "0" if pieces[0] == "0" else "".join(pieces)
