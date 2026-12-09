def solution(str1, str2):
    # str1이 str2의 부분 문자열인지 묻는 문제라 방향이 str1 in str2이고, 답은 1과 0이어야 하므로 int로 바꾼다
    # 시간 복잡도: O(n * m), n과 m은 str2와 str1의 길이
    return int(str1 in str2)
