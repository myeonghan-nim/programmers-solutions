def solution(skill, skill_trees):
    # 스킬트리에서 선행 순서에 있는 스킬만 남기면, 가능한 스킬트리는 그 결과가 skill의 앞부분과 똑같다(앞에서부터 빠짐없이 차례로 배웠다는 뜻). 순서에 없는 스킬은 어디에 있어도 상관없으니 지워도 된다.
    # 시간 복잡도: O(len(skill_trees) * 스킬트리 길이 * len(skill))
    answer = 0
    for skill_tree in skill_trees:
        ordered_only = "".join(learned for learned in skill_tree if learned in skill)
        if skill.startswith(ordered_only):
            answer += 1
    return answer
