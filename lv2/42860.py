def solution(name):
    # 위아래 조작과 좌우 이동은 서로 영향을 주지 않으므로 따로 최소를 구해 더한다. 위아래는 글자마다 A에서 올라가는 쪽과 Z에서 내려가는 쪽 중 짧은 쪽이다.
    # 좌우는 '연속한 A 구간 하나를 건너지 않고 남겨 두는' 경로만 보면 된다. 구간의 왼쪽 끝 글자 위치를 turn, 구간 뒤에 남은 글자 수를 tail이라 하면
    # 오른쪽으로 turn까지 갔다가 되돌아와 뒤쪽을 도는 길(2 * turn + tail)과, 뒤쪽을 먼저 돌고 되돌아와 turn까지 가는 길(turn + 2 * tail)이 있다.
    # 시간 복잡도: O(len(name))
    length = len(name)
    vertical = sum(min(ord(letter) - ord("A"), ord("Z") - ord(letter) + 1) for letter in name)

    horizontal = length - 1  # 되돌아가지 않고 오른쪽으로만 끝까지 가는 경우
    after_gap = 0
    for turn in range(length):
        # turn 뒤에서 A가 아닌 첫 글자의 위치는 turn이 커져도 줄지 않으므로 이전 값에서 이어 찾는다
        after_gap = max(after_gap, turn + 1)
        while after_gap < length and name[after_gap] == "A":
            after_gap += 1
        tail = length - after_gap
        horizontal = min(horizontal, 2 * turn + tail, turn + 2 * tail)
    return vertical + horizontal
