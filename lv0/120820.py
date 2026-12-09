def solution(age):
    # 태어난 해에 이미 1살이므로 출생 연도는 2022 - age + 1, 즉 2023 - age다
    # 시간 복잡도: O(1)
    return 2023 - age
