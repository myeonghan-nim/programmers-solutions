import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

class Solution {
    public int solution(int n1, int[][] g1, int n2, int[][] g2) {
        // f(u, v) = u와 v를 맞붙였을 때 그 아래 공통부분의 최대 크기 = 1 + (u의 자식들과 v의 자식들을 f(자식, 자식) 가중치로 잇는 최대 가중 이분 매칭)이고, 매칭은 헝가리안 알고리즘으로 구한다.
        // 시간 복잡도: O(n1 · n2 · d³) 이하 (d는 자식 수의 최댓값, n ≤ 100)
        List<Integer>[] children1 = new List[n1 + 1], children2 = new List[n2 + 1];
        int[] order1 = rootAt1(n1, g1, children1);
        int[] order2 = rootAt1(n2, g2, children2);

        int[][] common = new int[n1 + 1][n2 + 1];
        for (int i = n1 - 1; i >= 0; i--) {
            int u = order1[i];
            for (int j = n2 - 1; j >= 0; j--) {
                int v = order2[j];
                int size = Math.max(children1[u].size(), children2[v].size());
                int[][] weight = new int[size][size];
                for (int x = 0; x < children1[u].size(); x++) {
                    for (int y = 0; y < children2[v].size(); y++) {
                        weight[x][y] = common[children1[u].get(x)][children2[v].get(y)];
                    }
                }
                common[u][v] = 1 + maxMatching(weight);
            }
        }
        return common[1][1];
    }

    // 간선의 부모·자식 순서가 섞여 있어 1번에서 BFS로 자식 목록을 만들고, 부모가 자식보다 앞인 순서를 돌려준다
    private static int[] rootAt1(int n, int[][] edges, List<Integer>[] children) {
        List<Integer>[] adjacent = new List[n + 1];
        for (int v = 1; v <= n; v++) {
            adjacent[v] = new ArrayList<>();
            children[v] = new ArrayList<>();
        }
        for (int[] e : edges) {
            adjacent[e[0]].add(e[1]);
            adjacent[e[1]].add(e[0]);
        }
        int[] order = new int[n];
        boolean[] seen = new boolean[n + 1];
        order[0] = 1;
        seen[1] = true;
        for (int head = 0, tail = 1; head < tail; head++) {
            int v = order[head];
            for (int w : adjacent[v]) {
                if (!seen[w]) {
                    seen[w] = true;
                    children[v].add(w);
                    order[tail++] = w;
                }
            }
        }
        return order;
    }

    // 정사각 행렬의 최대 가중 완전 매칭 값 (가중치에 -1을 곱해 최소 비용 헝가리안 알고리즘을 쓴다)
    private static int maxMatching(int[][] weight) {
        int k = weight.length;
        if (k == 0) {
            return 0;
        }
        final int infinity = Integer.MAX_VALUE / 2;
        int[] u = new int[k + 1], v = new int[k + 1], match = new int[k + 1], way = new int[k + 1];
        for (int i = 1; i <= k; i++) {
            match[0] = i;
            int column = 0;
            int[] minimum = new int[k + 1];
            boolean[] used = new boolean[k + 1];
            Arrays.fill(minimum, infinity);
            do {
                used[column] = true;
                int row = match[column], delta = infinity, next = 0;
                for (int j = 1; j <= k; j++) {
                    if (used[j]) {
                        continue;
                    }
                    int reduced = -weight[row - 1][j - 1] - u[row] - v[j];
                    if (reduced < minimum[j]) {
                        minimum[j] = reduced;
                        way[j] = column;
                    }
                    if (minimum[j] < delta) {
                        delta = minimum[j];
                        next = j;
                    }
                }
                for (int j = 0; j <= k; j++) {
                    if (used[j]) {
                        u[match[j]] += delta;
                        v[j] -= delta;
                    } else {
                        minimum[j] -= delta;
                    }
                }
                column = next;
            } while (match[column] != 0);
            do {
                int previous = way[column];
                match[column] = match[previous];
                column = previous;
            } while (column != 0);
        }
        return v[0];  // 최소 비용이 -v[0]이고 비용은 가중치의 -1배다
    }
}
