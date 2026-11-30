def solution(board):
    # 규칙을 지킨 판은 세 조건을 모두 만족한다.
    # 1. 선공 O가 먼저 두고 번갈아 두므로 O는 X와 같거나 1개 많다
    # 2. O가 이겼다면 O가 마지막에 둔 것이므로 O가 1개 많다
    # 3. X가 이겼다면 X가 마지막에 둔 것이므로 개수가 같다
    # 둘 다 이긴 판은 2번과 3번을 동시에 만족할 수 없어 저절로 걸러진다
    # 시간 복잡도: O(1)
    cells = "".join(board)
    # 9칸을 한 줄로 이으면 가로는 3칸씩 자른 것, 세로는 3칸 간격, 대각선은 4칸 간격(0, 4, 8)과 2칸 간격(2, 4, 6)이다
    lines = [cells[0:3], cells[3:6], cells[6:9], cells[0::3], cells[1::3], cells[2::3], cells[0::4], cells[2:7:2]]
    lead = cells.count("O") - cells.count("X")
    if lead not in (0, 1):
        return 0
    if "OOO" in lines and lead != 1:
        return 0
    if "XXX" in lines and lead != 0:
        return 0
    return 1
