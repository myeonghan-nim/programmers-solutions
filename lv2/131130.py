def solution(cards):
    # 상자마다 다음에 열 상자가 하나로 정해져 있고 카드 번호가 겹치지 않으므로, 상자들은 서로 겹치지 않는 고리 여러 개로 나뉜다.
    # 어느 상자에서 시작하든 그 상자가 속한 고리 전체가 한 그룹이 되므로, 가장 큰 고리 두 개의 크기를 곱한 값이 최고 점수다.
    # 시간 복잡도: O(n log n)
    opened = [False] * len(cards)
    group_sizes = []
    for start in range(len(cards)):
        box = start
        size = 0
        while not opened[box]:
            opened[box] = True
            size += 1
            box = cards[box] - 1  # 카드 번호는 1부터, 인덱스는 0부터 센다
        if size:
            group_sizes.append(size)

    if len(group_sizes) < 2:  # 고리가 하나뿐이면 1번 그룹을 빼고 남는 상자가 없어 0점이다
        return 0
    group_sizes.sort(reverse=True)
    return group_sizes[0] * group_sizes[1]
