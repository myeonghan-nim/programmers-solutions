def solution(n, cores):
    # 시각 t까지 시작된 작업 수는 각 코어의 t // c + 1을 더한 값이라 t에 대해 단조 증가하므로, 이 값이 처음 n 이상이 되는 t를 이분 탐색한다. 그 시각에 비는 코어를 앞에서부터 세어 n번째 작업의 코어를 찾는다.
    # 시간 복잡도: O(C log(n * max(cores))), C는 코어 수
    def started(t):
        return sum(t // c + 1 for c in cores)

    if n <= len(cores):
        return n

    lo, hi = 0, n * max(cores)
    while lo < hi:
        mid = (lo + hi) // 2
        if started(mid) >= n:
            hi = mid
        else:
            lo = mid + 1

    count = started(lo - 1)
    for i, c in enumerate(cores, 1):
        if lo % c == 0:
            count += 1
            if count == n:
                return i
