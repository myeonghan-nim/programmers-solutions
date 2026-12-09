def solution(my_string, overwrite_string, s):
    # 덮어쓴 길이만큼 원래 글자가 사라지므로 뒷부분은 s + len(overwrite_string)부터 이어 붙인다
    # 시간 복잡도: O(n), n은 my_string의 길이
    return my_string[:s] + overwrite_string + my_string[s + len(overwrite_string) :]
