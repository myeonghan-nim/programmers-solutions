def solution(numbers):
    # 평균은 정수가 아닐 수 있으므로 몫만 남기는 // 대신 /로 나눈다
    return sum(numbers) / len(numbers)
