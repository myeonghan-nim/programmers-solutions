using System.Collections.Generic;

public class Solution {
    private bool[,] reach;  // reach[u, v]: u에서 도로만으로 v에 갈 수 있다
    private List<int> groups;
    private int[] matchedFrom;
    private bool[] tried;

    public int solution(int n, int[,] roads) {
        // 서로 오갈 수 있는 지점을 한 묶음으로 보면, 빠른 이동 없이 한 번에 도는 지점들은 도달 관계로 줄 세운 묶음의 사슬이다. 1번에서 모든 곳에 갈 수 있으므로 답은 (최소 사슬 수 - 1)이고, 최소 사슬 수는 묶음 수 - 도달 관계 이분 매칭 크기다.
        // 시간 복잡도: O(n(n + m) + n^3)
        var next = new List<int>[n + 1];
        for (int v = 1; v <= n; v++) {
            next[v] = new List<int>();
        }
        for (int i = 0; i < roads.GetLength(0); i++) {
            next[roads[i, 0]].Add(roads[i, 1]);
        }

        reach = new bool[n + 1, n + 1];
        for (int start = 1; start <= n; start++) {
            var queue = new Queue<int>();
            reach[start, start] = true;
            queue.Enqueue(start);
            while (queue.Count > 0) {
                int v = queue.Dequeue();
                foreach (int w in next[v]) {
                    if (!reach[start, w]) {
                        reach[start, w] = true;
                        queue.Enqueue(w);
                    }
                }
            }
        }

        // 서로 오갈 수 있는 지점 중 번호가 가장 작은 지점이 그 묶음을 대표한다
        groups = new List<int>();
        for (int v = 1; v <= n; v++) {
            bool smallest = true;
            for (int w = 1; w < v; w++) {
                if (reach[v, w] && reach[w, v]) {
                    smallest = false;
                    break;
                }
            }
            if (smallest) {
                groups.Add(v);
            }
        }

        matchedFrom = new int[n + 1];
        for (int v = 1; v <= n; v++) {
            matchedFrom[v] = -1;
        }
        int matched = 0;
        foreach (int u in groups) {
            tried = new bool[n + 1];
            if (TryMatch(u)) {
                matched++;
            }
        }
        return groups.Count - matched - 1;
    }

    // u 다음에 올 묶음을 찾는다 (이미 짝이 있으면 그 짝을 다른 곳으로 옮겨 본다)
    private bool TryMatch(int u) {
        foreach (int w in groups) {
            if (w == u || !reach[u, w] || tried[w]) {
                continue;
            }
            tried[w] = true;
            if (matchedFrom[w] < 0 || TryMatch(matchedFrom[w])) {
                matchedFrom[w] = u;
                return true;
            }
        }
        return false;
    }
}
