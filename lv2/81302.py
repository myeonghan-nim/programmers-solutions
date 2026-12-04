def solution(places):
    # 거리두기를 어기는 경우는 두 가지뿐이다. 응시자 바로 옆에 응시자가 있거나(거리 1), 빈 테이블 하나에 응시자 둘 이상이 붙어 있는 경우다(거리 2인데 사이가 파티션으로 막히지 않음).
    # 그래서 칸마다 상하좌우의 응시자 수를 세어, 응시자 칸은 1명 이상, 빈 테이블 칸은 2명 이상이면 어긴 것으로 본다.
    # 시간 복잡도: O(대기실 수 * 5 * 5)
    def keeps_distance(place):
        size = len(place)
        for row in range(size):
            for col in range(size):
                if place[row][col] == "X":
                    continue
                adjacent_people = sum(
                    place[near_row][near_col] == "P"
                    for near_row, near_col in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1))
                    if 0 <= near_row < size and 0 <= near_col < size
                )
                if adjacent_people >= (1 if place[row][col] == "P" else 2):
                    return False
        return True

    return [int(keeps_distance(place)) for place in places]
