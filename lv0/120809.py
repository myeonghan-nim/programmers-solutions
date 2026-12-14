def solution(numbers):
    # 원소마다 같은 연산을 한 번씩 적용하는 문제라 컴프리헨션 한 줄로 충분하다
    # 시간 복잡도: O(n), n은 numbers의 길이
    return [num * 2 for num in numbers]
