from collections import Counter


def solution(weights):
    # 좌석 거리가 2, 3, 4뿐이라 짝꿍이 되는 몸무게 비는 1:1, 2:3, 1:2, 3:4 네 가지다. 사람 수가 많아도 몸무게 종류는 적으므로 몸무게별 인원을 센 뒤, 각 몸무게를 가벼운 쪽으로 놓고 짝이 되는 무거운 몸무게의 인원을 곱해 더한다
    # 시간 복잡도: O(n)
    counts = Counter(weights)
    answer = 0
    for weight, count in counts.items():
        # 몸무게가 같은 사람끼리는 같은 거리에 앉으면 되므로 그 안에서 2명을 고르는 경우의 수만큼 짝이 생긴다
        answer += count * (count - 1) // 2
        for light_ratio, heavy_ratio in ((2, 3), (1, 2), (3, 4)):
            # 몸무게는 정수이므로 나누어떨어지지 않으면 짝이 될 몸무게가 없다
            if weight * heavy_ratio % light_ratio == 0:
                answer += count * counts[weight * heavy_ratio // light_ratio]
    return answer
