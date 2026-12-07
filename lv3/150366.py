def solution(commands):
    # 칸마다 자신이 속한 병합 그룹의 대표 칸 번호(group)를 두고, 값은 대표 칸에만 저장한다. 표가 2,500칸, 명령이 1,000개라 병합·해제 때 전체 칸을 훑어도 충분히 빠르다.
    # 시간 복잡도: O(len(commands) * 2500)
    size = 50 * 50
    group = list(range(size))
    value = [""] * size

    def cell(r, c):
        return (int(r) - 1) * 50 + (int(c) - 1)

    result = []
    for command in commands:
        op, *args = command.split()
        if op == "UPDATE" and len(args) == 3:
            value[group[cell(args[0], args[1])]] = args[2]
        elif op == "UPDATE":
            old, new = args
            for i in range(size):
                if value[i] == old:
                    value[i] = new
        elif op == "MERGE":
            g1, g2 = group[cell(args[0], args[1])], group[cell(args[2], args[3])]
            if g1 == g2:
                continue
            merged_value = value[g1] or value[g2]
            for i in range(size):
                if group[i] == g2:
                    group[i] = g1
            value[g1], value[g2] = merged_value, ""
        elif op == "UNMERGE":
            target = cell(args[0], args[1])
            g = group[target]
            kept = value[g]
            for i in range(size):
                if group[i] == g:
                    group[i] = i
                    value[i] = ""
            value[target] = kept
        else:
            result.append(value[group[cell(args[0], args[1])]] or "EMPTY")

    return result
