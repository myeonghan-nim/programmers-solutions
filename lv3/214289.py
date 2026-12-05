def solution(temperature, t1, t2, a, b, onboard):
    # 분마다 "실내온도가 이 값이 되기까지 쓴 최소 전력"을 온도별로 들고 간다. 1분 뒤 온도는 끄기(실외온도 쪽으로 1도, 전력 0), 유지(전력 b), 1도 올리거나 내리기(전력 a) 중 하나로 정해진다.
    # 시간 복잡도: O(len(onboard) * (실외온도와 쾌적 범위를 아우르는 온도 폭))
    lowest, highest = min(temperature, t1), max(temperature, t2)  # 실외온도와 쾌적 범위 사이를 벗어나면 전력만 더 든다.
    costs = {temperature: 0}
    for passenger in onboard[1:]:
        next_costs = {}
        for temp, cost in costs.items():
            drifted = temp + (temp < temperature) - (temp > temperature)
            for next_temp, next_cost in ((drifted, cost), (temp, cost + b), (temp - 1, cost + a), (temp + 1, cost + a)):
                if not lowest <= next_temp <= highest:
                    continue
                if passenger and not t1 <= next_temp <= t2:
                    continue
                if next_cost < next_costs.get(next_temp, float("inf")):
                    next_costs[next_temp] = next_cost
        costs = next_costs
    return min(costs.values())
