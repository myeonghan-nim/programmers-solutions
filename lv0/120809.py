def solution(numbers):
    # 원소마다 같은 연산을 한 번씩 적용하는 문제라 컴프리헨션 한 줄로 충분하다
    return [n * 2 for n in numbers]
