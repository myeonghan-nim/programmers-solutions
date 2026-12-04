from collections import deque


def solution(bridge_length, weight, truck_weights):
    # 1초씩 흘려보내지 않고 트럭마다 '다리에 오르는 시각'만 계산한다. 오른 시각이 정해지면 내리는 시각은 거기에 bridge_length를 더한 값이고, 답은 마지막 트럭이 내리는 시각이다.
    # 트럭은 앞 트럭보다 1초 이상 늦게 오르고, 무게가 넘치면 앞 트럭이 내리는 시각까지 기다린다. 서로 다른 초에 올라 bridge_length초 뒤에 내리므로 대수 제한은 저절로 지켜진다.
    # 시간 복잡도: O(len(truck_weights))
    on_bridge = deque()  # (내리는 시각, 무게)
    load = 0
    time = 0
    for truck in truck_weights:
        time += 1
        while on_bridge and on_bridge[0][0] <= time:
            load -= on_bridge.popleft()[1]
        while load + truck > weight:
            time, left_weight = on_bridge.popleft()
            load -= left_weight
        on_bridge.append((time + bridge_length, truck))
        load += truck
    return time + bridge_length
