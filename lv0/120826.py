def solution(my_string, letter):
    # 문자열에는 글자를 지우는 메서드가 따로 없으므로 빈 문자열로 바꾸는 것이 곧 삭제이고, replace는 일치하는 모든 자리를 한 번에 바꾼다
    # 시간 복잡도: O(n), n은 my_string의 길이
    return my_string.replace(letter, "")
