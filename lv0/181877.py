def solution(my_string):
    # upper는 이미 대문자인 글자는 그대로 두므로 소문자만 골라 바꿀 필요가 없다
    # 시간 복잡도: O(n), n은 my_string의 길이
    return my_string.upper()
