import heapq


def solution(n, k, enemy):
    # 지금까지 지나온 라운드 중 적이 가장 많았던 k개에 무적권을 쓰는 것이 병사를 가장 아끼는 방법이다.
    # 새 라운드를 일단 무적권으로 막는다고 치고 최소 힙에 넣은 뒤, k개를 넘으면 그중 적이 가장 적은 라운드를 병사로 막는 쪽으로 돌린다.
    # 시간 복잡도: O(m log k) (m은 라운드의 수)
    soldiers = n
    shielded = []  # 무적권으로 막기로 한 라운드들의 적 수
    for round_index, enemy_count in enumerate(enemy):
        heapq.heappush(shielded, enemy_count)
        if len(shielded) > k:
            soldiers -= heapq.heappop(shielded)
            if soldiers < 0:
                return round_index
    return len(enemy)
