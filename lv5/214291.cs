using System.Collections.Generic;

public class Solution {
    private int[] parent;

    public string[] solution(int n, int[,] queries) {
        // 같은 쿼리로 들어온 원소들을 묶음 하나(유니온 파인드)로 보면, 집합은 들어온 시각 순으로 줄 선 묶음들의 연결 리스트다. 1번은 y 집합의 묶음을 모두 새 묶음 하나로 합쳐 x 집합 끝에 붙이고, 2번은 x 묶음부터 y 묶음까지 잘라 새 묶음 하나로 합친다.
        // 시간 복잡도: O((n + q) α(n + q)) 분할 상환 (q는 쿼리 수, 묶음을 합칠 때마다 묶음 수가 줄어든다)
        int q = queries.GetLength(0);
        int size = n + q + 1;  // 0..n-1은 처음 묶음(원소 자신), n + i는 i번째 쿼리가 만드는 묶음
        parent = new int[size];
        var time = new int[size];  // 묶음 안 원소들이 지금 집합에 들어온 쿼리 번호
        var previous = new int[size];
        var next = new int[size];
        var setOf = new int[size];
        var head = new int[n + q + 1];
        var tail = new int[n + q + 1];
        for (int v = 0; v < size; v++) {
            parent[v] = v;
            previous[v] = -1;
            next[v] = -1;
            setOf[v] = v;
            head[v] = v < n ? v : -1;
            tail[v] = head[v];
        }
        int newSet = n;

        var answer = new List<string>();
        for (int i = 1; i <= q; i++) {
            int kind = queries[i - 1, 0];
            int groupX = Find(queries[i - 1, 1]), groupY = Find(queries[i - 1, 2]);
            if (kind == 3) {
                answer.Add(setOf[groupX] == setOf[groupY] ? "Yes" : "No");
                continue;
            }

            int merged = n + i;
            time[merged] = i;
            if (kind == 1) {
                int setX = setOf[groupX], setY = setOf[groupY];
                if (setX == setY) {
                    continue;
                }
                for (int g = head[setY]; g != -1; g = next[g]) {
                    parent[g] = merged;
                }
                previous[merged] = tail[setX];
                next[tail[setX]] = merged;
                tail[setX] = merged;
                setOf[merged] = setX;
            } else {
                if (time[groupX] > time[groupY]) {
                    continue;  // 옮길 원소가 없어 새 집합은 바로 사라진다
                }
                int set = setOf[groupX];
                int before = previous[groupX], after = next[groupY];
                for (int g = groupX; ; g = next[g]) {
                    parent[g] = merged;
                    if (g == groupY) {
                        break;
                    }
                }
                if (before != -1) {
                    next[before] = after;
                } else {
                    head[set] = after;
                }
                if (after != -1) {
                    previous[after] = before;
                } else {
                    tail[set] = before;
                }
                setOf[merged] = newSet;
                head[newSet] = merged;
                tail[newSet] = merged;
                newSet++;
            }
        }
        return answer.ToArray();
    }

    private int Find(int v) {
        int root = v;
        while (parent[root] != root) {
            root = parent[root];
        }
        while (parent[v] != root) {
            int up = parent[v];
            parent[v] = root;
            v = up;
        }
        return root;
    }
}
