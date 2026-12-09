def solution(my_string):
    # 대문자와 소문자를 동시에 맞바꿔야 하므로 upper와 lower를 차례로 쓰면 안 되고, 글자마다 반대로 바꾸는 swapcase를 쓴다
    # 시간 복잡도: O(n), n은 my_string의 길이
    return my_string.swapcase()
