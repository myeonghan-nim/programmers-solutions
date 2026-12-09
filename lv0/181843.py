def solution(my_string, target):
    # 문자열끼리의 in은 한 글자가 아니라 연속한 부분 문자열 전체가 들어 있는지 확인하므로 target이 여러 글자여도 그대로 쓸 수 있다
    # 시간 복잡도: O(n * m), n과 m은 my_string과 target의 길이
    return int(target in my_string)
