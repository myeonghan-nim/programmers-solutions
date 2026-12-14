def solution(a, b, g, s, w, t):
    # 시간 T를 이분 탐색한다. T 안에 각 도시가 나를 수 있는 양(cap)이 정해지면, 금만 a 이상, 은만 b 이상, 금과 은 합이 a+b 이상 나를 수 있을 때 T 안에 가능하다. 세 조건이 모두 맞으면 각 도시가 금·은 비율을 나눠 맞출 수 있기 때문이다.
    # 시간 복잡도: O(n log((a+b) * max(t)))
    def can_deliver(time):
        gold = silver = total = 0
        for gi, si, wi, ti in zip(g, s, w, t):
            trips = (time + ti) // (2 * ti)  # 마지막 편도는 돌아오지 않아도 되므로 T+t를 왕복 시간으로 나눈다
            cap = trips * wi
            gold += min(gi, cap)
            silver += min(si, cap)
            total += min(gi + si, cap)
        return gold >= a and silver >= b and total >= a + b

    low, high = 0, 4 * 10**14 + 10**5  # 최악: 2*10^9 kg을 w=1, t=10^5인 트럭 하나가 나르는 경우
    while low < high:
        mid = (low + high) // 2
        if can_deliver(mid):
            high = mid
        else:
            low = mid + 1
    return low
