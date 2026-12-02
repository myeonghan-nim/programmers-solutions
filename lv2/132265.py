from collections import Counter


def solution(topping):
    # 자르는 위치를 오른쪽으로 한 칸 옮기면 토핑 하나만 오른쪽 조각에서 왼쪽 조각으로 넘어간다. 왼쪽은 집합으로, 오른쪽은 종류별 남은 개수로 들고 있으면 위치마다 가짓수를 처음부터 다시 세지 않아도 된다.
    # 시간 복잡도: O(n)
    left = set()
    right = Counter(topping)
    ways = 0
    for kind in topping:
        left.add(kind)
        right[kind] -= 1
        if right[kind] == 0:
            del right[kind]  # 개수가 0인 종류를 지워야 len(right)가 오른쪽 조각의 가짓수가 된다
        ways += len(left) == len(right)
    return ways
