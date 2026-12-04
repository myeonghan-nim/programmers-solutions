from math import isqrt

MAX_BLOCK = 10_000_000


def solution(begin, end):
    # 블록 n은 n의 배수 자리(n 자신은 제외)에 놓이고 큰 번호가 나중에 덮어쓰므로, 각 자리에는 그 수 자신을 뺀 약수 가운데 10,000,000 이하인 가장 큰 수가 남는다.
    # 자리마다 약수를 하나씩 찾으면 느리므로, 나누는 수를 2부터 키워 가며 구간 안에 있는 그 배수 자리만 찾아간다.
    # 시간 복잡도: O(sqrt(end) + (end - begin) * log(end))
    blocks = [1] * (end - begin + 1)
    decided = [False] * len(blocks)
    for divisor in range(2, isqrt(end) + 1):
        # 나누는 수가 몫보다 크지 않은 쌍만 보면 약수를 모두 다루므로 divisor의 제곱부터 시작한다.
        first = max(divisor * divisor, -(-begin // divisor) * divisor)
        for position in range(first, end + 1, divisor):
            i = position - begin
            if decided[i]:
                continue
            # 나누는 수가 커질수록 몫은 작아지므로, 처음으로 한도 안에 들어온 몫이 가장 큰 블록이다.
            if position // divisor <= MAX_BLOCK:
                blocks[i] = position // divisor
                decided[i] = True
            else:
                # 몫이 한도를 넘으면 그 블록은 없으므로 나누는 수 쪽을 후보로 남긴다. 나누는 수는 sqrt(1,000,000,000) 이하(약 31,623)라 언제나 한도 안이다.
                blocks[i] = divisor

    if begin == 1:
        blocks[0] = 0  # 1번 자리에는 어떤 블록도 놓이지 않는다.
    return blocks
