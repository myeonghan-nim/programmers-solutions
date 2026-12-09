def solution(my_string):
    # 대문자는 소문자보다 문자 코드가 작아 그대로 정렬하면 앞에 몰리므로, 먼저 소문자로 바꾼 뒤 정렬한다
    # 시간 복잡도: O(n log n), n은 my_string의 길이
    return "".join(sorted(my_string.lower()))
