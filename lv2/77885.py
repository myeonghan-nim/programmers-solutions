def solution(numbers):
    # x보다 커지려면 0인 비트 하나를 1로 바꿔야 하고, 가장 낮은 0 비트를 바꿀 때 가장 조금 커진다. 남은 한 번은 그 바로 아래 비트(1)를 0으로 바꿔 최대한 다시 줄이는 데 쓴다.
    # 짝수는 가장 낮은 0 비트가 맨 끝이라 그 아래 비트가 없고(lowest_zero >> 1이 0), 그래서 답이 x + 1이 된다.
    # 시간 복잡도: O(len(numbers))
    answer = []
    for x in numbers:
        lowest_zero = ~x & (x + 1)
        answer.append(x + lowest_zero - (lowest_zero >> 1))
    return answer
