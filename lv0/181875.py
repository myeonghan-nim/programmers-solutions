def solution(str_arr):
    # 대소문자를 정하는 기준이 문자열 내용이 아니라 인덱스의 홀짝이므로 enumerate로 인덱스를 함께 꺼낸다
    # 시간 복잡도: O(n), n은 str_arr의 전체 글자 수
    return [s.upper() if i % 2 else s.lower() for i, s in enumerate(str_arr)]
