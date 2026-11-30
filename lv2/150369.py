def solution(cap, n, deliveries, pickups):
    # 가장 먼 집은 언젠가 반드시 다녀와야 하므로 먼 집부터 처리한다. 한 번 왕복하면 가는 길에 cap개를 배달하고 오는 길에 cap개를 수거할 수 있어서, 그 집에 필요한 만큼 왕복하고 남는 여유는 더 가까운 집 몫을 미리 처리한 것으로 넘긴다
    # 시간 복잡도: O(n)
    answer = 0
    # 아직 처리하지 못한 상자 수. 음수면 앞선 왕복에서 남은 여유라는 뜻이다
    remaining_deliveries = remaining_pickups = 0
    for house in range(n, 0, -1):
        remaining_deliveries += deliveries[house - 1]
        remaining_pickups += pickups[house - 1]
        most_remaining = max(remaining_deliveries, remaining_pickups)
        if most_remaining > 0:
            trips = (most_remaining + cap - 1) // cap  # cap으로 나눈 올림
            remaining_deliveries -= trips * cap
            remaining_pickups -= trips * cap
            answer += trips * house * 2
    return answer
