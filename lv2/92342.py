from itertools import product


def solution(n, info):
    # 라이언이 어떤 점수를 가져가려면 어피치보다 딱 한 발만 더 맞히면 되고, 가져가지 않을 점수에는 쏠수록 손해다.
    # 그래서 10점부터 1점까지 "가져간다/포기한다"를 고르는 2^10가지만 살펴보고, 남는 화살은 모두 0점에 쏜다.
    # 시간 복잡도: O(2^10 * 10) (n과 무관하게 고정)
    candidates = []
    for wins in product((True, False), repeat=10):
        shots = [info[i] + 1 if wins[i] else 0 for i in range(10)]
        leftover = n - sum(shots)
        if leftover < 0:
            continue

        diff = 0
        for i in range(10):
            if wins[i]:
                diff += 10 - i
            elif info[i]:  # 둘 다 한 발도 못 맞힌 점수는 아무도 가져가지 않는다
                diff -= 10 - i
        if diff > 0:
            # 점수 차가 같으면 낮은 점수를 더 많이 맞힌 쪽을 골라야 하므로, 0점부터 나열한 순서로 저장해 튜플 비교에 맡긴다
            candidates.append((diff, [leftover] + shots[::-1]))

    return max(candidates)[1][::-1] if candidates else [-1]
