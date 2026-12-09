def solution(my_string):
    # 먼저 전부 소문자로 만든 뒤 'a'만 'A'로 바꾸면 조건을 한 번에 만족한다
    # 시간 복잡도: O(n), n은 my_string의 길이
    return my_string.lower().replace("a", "A")
