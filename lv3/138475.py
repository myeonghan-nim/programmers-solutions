def solution(e, starts):
    # 억억단에서 n이 등장하는 횟수는 n의 약수 개수다. e까지 약수 개수를 체로 구한 뒤, 뒤에서부터 "s 이상 e 이하에서 가장 많이 등장한 수"를 채워 두면 각 s는 바로 답할 수 있다.
    # 시간 복잡도: O(e log e)
    divisors = [0] * (e + 1)
    i = 1
    while i * i <= e:
        # i * j(j > i) 쌍은 약수 i와 j를 함께 세므로 2를 더하고, i * i는 한 번만 센다
        divisors[i * i] += 1
        for multiple in range(i * (i + 1), e + 1, i):
            divisors[multiple] += 2
        i += 1

    best = [0] * (e + 1)
    best[e] = e
    for n in range(e - 1, 0, -1):
        # 같으면 더 작은 수가 답이므로 >=로 갱신한다
        best[n] = n if divisors[n] >= divisors[best[n + 1]] else best[n + 1]

    return [best[s] for s in starts]
