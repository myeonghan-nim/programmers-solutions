def solution(my_string):
    # 숫자는 모두 한 자리이므로, 문자열에서 숫자 글자만 골라 정수로 바꿔 전부 더한다
    # 시간 복잡도: O(n), n은 my_string의 길이
    return sum(int(c) for c in my_string if c.isdigit())
