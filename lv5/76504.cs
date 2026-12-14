using System;
using System.Collections.Generic;

public class Solution {
    public long[] solution(int n, int z, int[,] roads, long[] queries) {
        // 행동열에서 번 돈의 z 나머지가 같은 두 시점 사이는 순간 이동과 가만히 있기로 바꿔도 턴이 늘지 않아, 이동으로 번 돈은 z² 미만이다. 그래서 z² + z원 미만은 (돈, 도시) DP로 구하고, 그 이상은 z원마다 1턴을 더한다.
        // 시간 복잡도: O(z² (n + m) + q) (m은 도로 수, q는 쿼리 수)
        const int Unreachable = int.MaxValue / 2;
        int limit = z * z + z;
        var incoming = new List<int[]>[n];  // 도시 v로 들어오는 도로의 (출발 도시, 가중치)
        for (int v = 0; v < n; v++) {
            incoming[v] = new List<int[]>();
        }
        for (int i = 0; i < roads.GetLength(0); i++) {
            incoming[roads[i, 1]].Add(new[] { roads[i, 0], roads[i, 2] });
        }

        // turns[m % (z + 1)][v]: 돈이 정확히 m원이고 도시 v에 있을 때의 최소 턴 (직전 z줄만 필요해 돌려 쓴다)
        var turns = new int[z + 1][];
        for (int k = 0; k <= z; k++) {
            turns[k] = new int[n];
        }
        var best = new long[limit];  // best[m]: 정확히 m원을 버는 최소 턴
        for (int m = 0; m < limit; m++) {
            int[] row = turns[m % (z + 1)];
            for (int v = 0; v < n; v++) {
                row[v] = m == 0 && v == 0 ? 0 : Unreachable;
                if (m >= z) {
                    row[v] = Math.Min(row[v], turns[(m - z) % (z + 1)][v] + 1);
                }
                foreach (int[] road in incoming[v]) {
                    if (m >= road[1]) {
                        row[v] = Math.Min(row[v], turns[(m - road[1]) % (z + 1)][road[0]] + 1);
                    }
                }
            }
            int fewest = Unreachable;
            for (int v = 0; v < n; v++) {
                fewest = Math.Min(fewest, row[v]);
            }
            // 순간 이동: 같은 돈으로 아무 도시에나 한 턴 뒤에 있을 수 있다
            for (int v = 0; v < n; v++) {
                row[v] = Math.Min(row[v], fewest + 1);
            }
            best[m] = fewest >= Unreachable ? -1 : fewest;
        }

        var answer = new long[queries.Length];
        for (int i = 0; i < queries.Length; i++) {
            long c = queries[i];
            if (c < limit) {
                answer[i] = best[c];
                continue;
            }
            long baseMoney = z * z + (c - z * z) % z;
            answer[i] = best[baseMoney] < 0 ? -1 : best[baseMoney] + (c - baseMoney) / z;
        }
        return answer;
    }
}
