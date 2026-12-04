from collections import Counter
from itertools import combinations


def solution(orders, course):
    # 코스 크기마다 모든 주문에서 그 크기의 메뉴 조합을 전부 뽑아 몇 명이 주문했는지 세고, 가장 많이 주문된 조합을 2명 이상일 때만 고른다. 같은 횟수로 가장 많은 조합이 여럿이면 모두 넣는다.
    # 시간 복잡도: O(len(orders) * 2^10) (주문 하나의 메뉴가 최대 10개라 뽑히는 조합이 모두 합쳐 2^10개 이하)
    answer = []
    for size in course:
        # 주문마다 메뉴 순서가 달라서("XYZ"와 "ZYX") 정렬한 뒤에 뽑아야 같은 조합이 같은 문자열로 세어진다.
        counts = Counter("".join(menus) for order in orders for menus in combinations(sorted(order), size))
        most_ordered = max(counts.values(), default=0)
        if most_ordered >= 2:
            answer += [menus for menus, count in counts.items() if count == most_ordered]
    return sorted(answer)
