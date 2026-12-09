def solution(n, weak, dist):
    # 원을 시작 취약 지점마다 직선으로 펴고, 투입한 친구 집합(비트마스크)별로 앞에서부터 연속으로 점검한 취약 지점 수의 최댓값을 DP로 구한다. 모든 지점을 덮는 집합 중 가장 작은 것이 답이다.
    # 시간 복잡도: O(W * 2^D * D * W), W는 취약 지점 수, D는 친구 수
    m, d = len(weak), len(dist)
    line = weak + [w + n for w in weak]
    answer = d + 1

    for start in range(m):
        covered = [-1] * (1 << d)
        covered[0] = 0
        for mask in range(1 << d):
            i = covered[mask]
            if i < 0:
                continue
            if i == m:
                answer = min(answer, bin(mask).count("1"))
                continue
            # 친구는 아직 점검하지 않은 첫 지점에서 출발해야 가장 멀리 덮는다.
            first = line[start + i]
            for f in range(d):
                if mask >> f & 1:
                    continue
                j = i
                while j < m and line[start + j] <= first + dist[f]:
                    j += 1
                nxt = mask | 1 << f
                covered[nxt] = max(covered[nxt], j)

    return answer if answer <= d else -1
