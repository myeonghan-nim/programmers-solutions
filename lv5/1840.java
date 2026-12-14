import java.util.ArrayList;
import java.util.List;

class Solution {
    private int[] a, b, startSide, targetSide;
    private boolean[] inStart, inTarget, visited;

    public int[][] solution(int n, int m, int[] a, int[] b, int k, int m1, int m2, int[] e1, int[] e2) {
        // 대칭차는 두 매칭 간선이 번갈아 나오는 경로·사이클이고, M_t 간선을 넣기 직전에 붙은 M_0 간선을 빼면 덩어리마다 크기가 많아야 2 준다. M_t가 많은 경로 → 같은 것 → M_0가 많은 경로 순이면 항상 k - 2 이상이다.
        // 시간 복잡도: O(n + m)
        this.a = a;
        this.b = b;
        inStart = new boolean[m + 1];
        inTarget = new boolean[m + 1];
        for (int e : e1) {
            inStart[e] = true;
        }
        for (int e : e2) {
            inTarget[e] = true;
        }
        // 정점마다 붙은 대칭차 간선: M_0에만 있는 것, M_t에만 있는 것 (각각 많아야 하나)
        startSide = new int[n + 1];
        targetSide = new int[n + 1];
        for (int e = 1; e <= m; e++) {
            if (inStart[e] == inTarget[e]) {
                continue;
            }
            int[] side = inStart[e] ? startSide : targetSide;
            side[a[e - 1]] = e;
            side[b[e - 1]] = e;
        }

        visited = new boolean[m + 1];
        List<int[]> growing = new ArrayList<>(), even = new ArrayList<>(), shrinking = new ArrayList<>();
        List<Boolean> evenIsCycle = new ArrayList<>();
        for (int v = 1; v <= n; v++) {
            if ((startSide[v] != 0) == (targetSide[v] != 0)) {
                continue;  // 경로의 끝점이 아니다
            }
            int first = startSide[v] != 0 ? startSide[v] : targetSide[v];
            if (visited[first]) {
                continue;
            }
            int[] path = walk(v, first);
            int balance = 0;  // M_t 간선 수 - M_0 간선 수
            for (int e : path) {
                balance += inTarget[e] ? 1 : -1;
            }
            if (balance > 0) {
                growing.add(path);
            } else if (balance == 0) {
                even.add(path);
                evenIsCycle.add(false);
            } else {
                shrinking.add(path);
            }
        }
        for (int e = 1; e <= m; e++) {
            if (inStart[e] != inTarget[e] && !visited[e]) {
                even.add(walk(a[e - 1], e));
                evenIsCycle.add(true);
            }
        }

        List<int[]> steps = new ArrayList<>();
        boolean[] removed = new boolean[m + 1];
        for (int[] path : growing) {
            transform(path, false, removed, steps);
        }
        for (int i = 0; i < even.size(); i++) {
            transform(even.get(i), evenIsCycle.get(i), removed, steps);
        }
        for (int[] path : shrinking) {
            transform(path, false, removed, steps);
        }
        return steps.toArray(new int[0][]);
    }

    // v에서 간선 first로 출발해 두 매칭 간선을 번갈아 따라간다
    private int[] walk(int v, int first) {
        List<Integer> edges = new ArrayList<>();
        int e = first;
        while (e != 0 && !visited[e]) {
            visited[e] = true;
            edges.add(e);
            v = a[e - 1] + b[e - 1] - v;
            e = inStart[e] ? targetSide[v] : startSide[v];
        }
        int[] path = new int[edges.size()];
        for (int i = 0; i < path.length; i++) {
            path[i] = edges.get(i);
        }
        return path;
    }

    // 경로(또는 사이클) 순서대로 M_t 간선을 넣고, 넣기 직전에 양옆의 M_0 간선을 뺀다
    private void transform(int[] path, boolean cycle, boolean[] removed, List<int[]> steps) {
        int length = path.length;
        for (int i = 0; i < length; i++) {
            if (!inTarget[path[i]]) {
                continue;
            }
            for (int j : new int[] {i - 1, i + 1}) {
                if (cycle) {
                    j = (j + length) % length;
                }
                if (0 <= j && j < length && inStart[path[j]] && !removed[path[j]]) {
                    removed[path[j]] = true;
                    steps.add(new int[] {0, path[j]});
                }
            }
            steps.add(new int[] {1, path[i]});
        }
        for (int e : path) {
            if (inStart[e] && !removed[e]) {
                removed[e] = true;
                steps.add(new int[] {0, e});
            }
        }
    }
}
