def solution(my_string):
    # 단어 사이 공백이 하나뿐이라 split(" ")과 결과가 같지만, 인자 없는 split()은 공백이 여러 개여도 빈 문자열을 만들지 않아 더 안전하다
    # 시간 복잡도: O(n), n은 my_string의 길이
    return my_string.split()
