import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class Solution {
    private static final int INF = Integer.MAX_VALUE / 2;

    public int solution(int n, int m, int[][] edge_list, int k, int[] gps_log) {
        // fix[v]는 지금 시각에 거점 v에 있도록 고친 최소 횟수다. 한 시각씩 나아가며 머물기나 도로 이동으로 옮기고, 기록과 다른 거점이면 1을 더한다.
        // 시간 복잡도: O(k * (n + m))
        List<List<Integer>> next = new ArrayList<>();
        for (int v = 0; v <= n; v++) {
            next.add(new ArrayList<>());
            next.get(v).add(v);
        }
        for (int[] edge : edge_list) {
            next.get(edge[0]).add(edge[1]);
            next.get(edge[1]).add(edge[0]);
        }

        int[] fix = new int[n + 1];
        Arrays.fill(fix, INF);
        fix[gps_log[0]] = 0;
        for (int t = 1; t < k; t++) {
            int[] moved = new int[n + 1];
            Arrays.fill(moved, INF);
            for (int u = 1; u <= n; u++) {
                if (fix[u] == INF) {
                    continue;
                }
                for (int v : next.get(u)) {
                    moved[v] = Math.min(moved[v], fix[u] + (v == gps_log[t] ? 0 : 1));
                }
            }
            fix = moved;
        }

        // 도착 거점은 바꿀 수 없으므로 기록된 도착 거점의 값만 본다.
        int answer = fix[gps_log[k - 1]];
        return answer == INF ? -1 : answer;
    }
}
