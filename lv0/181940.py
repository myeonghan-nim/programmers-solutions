def solution(my_string, k):
    # 문자열에 정수를 곱하면 수 계산이 아니라 반복이 되므로, k번 이어 붙이는 반복문을 쓸 필요가 없다
    # 시간 복잡도: O(n * k), n은 my_string의 길이
    return my_string * k
