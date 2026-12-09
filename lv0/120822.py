def solution(my_string):
    # 문자열에는 reverse 메서드가 없고 내용을 고칠 수도 없으므로 [::-1] 슬라이스로 뒤집힌 새 문자열을 만든다
    # 시간 복잡도: O(n), n은 my_string의 길이
    return my_string[::-1]
