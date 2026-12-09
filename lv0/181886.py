def solution(names):
    # 5칸 간격 슬라이스 [::5]를 쓰면 각 그룹의 맨 앞 사람만 뽑힌다
    # 시간 복잡도: O(n), n은 names의 길이
    return names[::5]
