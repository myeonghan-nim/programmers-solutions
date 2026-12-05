from heapq import heapreplace


def total_wait(requests, mentors):
    # 요청이 시각순으로 들어오므로 앞에서부터 차례로, 가장 먼저 비는 멘토에게 맡기면 문제의 상담 규칙과 같다.
    # 시간 복잡도: O(len(requests) * log mentors)
    free_at = [0] * mentors  # 멘토별로 상담이 끝나 비는 시각을 담은 최소 힙
    waited = 0
    for start, duration in requests:
        begin = max(start, free_at[0])
        waited += begin - start
        heapreplace(free_at, begin + duration)
    return waited


def solution(k, n, reqs):
    # 유형끼리는 서로 영향을 주지 않으므로 유형마다 멘토가 m명일 때의 대기 시간을 따로 구해 두고, 멘토 n명을 유형별로 나누는 방법 중 합이 가장 작은 것을 DP로 고른다.
    # 시간 복잡도: O(n * len(reqs) * log n + k * n^2)
    requests_by_type = [[] for _ in range(k)]
    for start, duration, counsel_type in reqs:
        requests_by_type[counsel_type - 1].append((start, duration))

    max_mentors = n - k + 1  # 다른 유형에 한 명씩은 남겨야 한다.
    best = [0] + [float("inf")] * n  # best[used]: 지금까지 본 유형들에 멘토를 정확히 used명 썼을 때의 최소 대기 시간
    for requests in requests_by_type:
        waits = [total_wait(requests, mentors) for mentors in range(1, max_mentors + 1)]
        best = [
            min((best[used - mentors] + waits[mentors - 1] for mentors in range(1, min(used, max_mentors) + 1)), default=float("inf"))
            for used in range(n + 1)
        ]
    return best[n]  # 멘토가 늘어서 대기 시간이 길어지는 일은 없으므로 n명을 모두 쓴 경우가 최소다.
