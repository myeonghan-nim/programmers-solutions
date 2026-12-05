def solution(coin, cards):
    # 뽑은 카드를 살지는 그 자리에서 정하지 않고 미뤄 둔다. 낼 쌍이 필요해진 라운드에 동전이 가장 적게 드는 쌍부터 그때 산 것으로 쳐도 결과가 같으므로, 동전 0개, 1개, 2개짜리 쌍의 수만 센다.
    # 시간 복잡도: O(n)
    n = len(cards)
    hand = set(cards[: n // 3])
    drawn = set()
    # pairs_by_cost[k]는 동전 k개로 낼 수 있는 쌍의 수다. 처음 손패 안의 쌍은 두 카드에서 한 번씩 세어지므로 2로 나눈다.
    pairs_by_cost = [sum(n + 1 - card in hand for card in hand) // 2, 0, 0]
    round_number = 1
    for i in range(n // 3, n, 2):
        for card in cards[i : i + 2]:
            if n + 1 - card in hand:
                pairs_by_cost[1] += 1
            elif n + 1 - card in drawn:
                pairs_by_cost[2] += 1
            drawn.add(card)
        for cost in range(3):
            if pairs_by_cost[cost] and coin >= cost:
                pairs_by_cost[cost] -= 1
                coin -= cost
                break
        else:
            return round_number
        round_number += 1
    return round_number
