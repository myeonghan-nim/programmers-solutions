import java.util.Arrays;

class Solution {
    public int solution(int n, int[][] triangle, int[][] v) {
        // 내부가 비려면 모든 핀이 세 볼록 주머니(고무줄과 변 사이)에 들어가고, 두 주머니는 공유 꼭짓점을 지나는 직선으로 갈리므로 A·B·C에서 각도 순으로 세운 핀 순서를 자르는 가장 작은 위치 (a, b, c)를 센다.
        // 시간 복잡도: O(n²)
        n = v.length;  // 채점 데이터의 n이 실제 핀 개수와 다를 수 있어 배열 길이를 쓴다
        long[] a = toLong(triangle[0]), b = toLong(triangle[1]), c = toLong(triangle[2]);
        long[][] pins = new long[n][];
        for (int i = 0; i < n; i++) {
            pins[i] = toLong(v[i]);
        }
        // rank*: 꼭짓점에서 본 각도 순위, order*: 순위별 핀 번호
        int[] orderA = angularOrder(a, b, c, pins);  // A에서 AB 쪽부터 (앞쪽이 AB 주머니, 뒤쪽이 CA 주머니)
        int[] orderB = angularOrder(b, c, a, pins);  // B에서 BC 쪽부터 (앞쪽이 BC, 뒤쪽이 AB)
        int[] orderC = angularOrder(c, a, b, pins);  // C에서 CA 쪽부터 (앞쪽이 CA, 뒤쪽이 BC)
        int[] rankA = ranks(orderA), rankB = ranks(orderB), rankC = ranks(orderC);

        int none = n + 1;
        // lowest[i][j]: A순위 < i, B순위 < j 인 핀의 가장 작은 C순위 → 이 핀들은 C에서도 앞이면 안 되므로 c ≤ lowest
        int[][] lowest = new int[n + 1][n + 1];
        Arrays.fill(lowest[0], none);
        for (int i = 1; i <= n; i++) {
            int p = orderA[i - 1];
            for (int j = 0; j <= n; j++) {
                lowest[i][j] = Math.min(lowest[i - 1][j], rankB[p] < j ? rankC[p] : none);
            }
        }
        // highest[i][j]: A순위 ≥ i, B순위 ≥ j 인 핀의 가장 큰 C순위 → 이 핀들은 C에서도 뒤면 안 되므로 c > highest
        int[][] highest = new int[n + 2][n + 1];
        Arrays.fill(highest[n], -1);
        Arrays.fill(highest[n + 1], -1);
        for (int i = n - 1; i >= 0; i--) {
            int p = orderA[i];
            for (int j = 0; j <= n; j++) {
                highest[i][j] = Math.max(highest[i + 1][j], rankB[p] >= j ? rankC[p] : -1);
            }
        }
        // goodC[i][k]: c = 0..k-1 중 "c = 0 이거나 C순위 c-1 핀(CA 주머니의 마지막)의 A순위 ≥ i" 인 c의 개수
        int[][] goodC = new int[n + 1][n + 2];
        for (int i = 0; i <= n; i++) {
            for (int k = 0; k <= n; k++) {
                boolean good = k == 0 || rankA[orderC[k - 1]] >= i;
                goodC[i][k + 1] = goodC[i][k] + (good ? 1 : 0);
            }
        }

        int count = 0;
        for (int i = 0; i <= n; i++) {
            for (int j = 0; j <= n; j++) {
                if (i > 0 && rankB[orderA[i - 1]] < j) {
                    continue;  // A순위 i-1 핀은 AB 주머니의 마지막이어야 하므로 B에서 뒤쪽이어야 한다
                }
                int low = highest[i][j] + 1;
                int high = Math.min(lowest[i][j], n);
                if (j > 0) {
                    high = Math.min(high, rankC[orderB[j - 1]]);  // B순위 j-1 핀은 BC 주머니의 마지막이어야 하므로 C에서 뒤쪽이어야 한다
                }
                if (low <= high) {
                    count += goodC[i][high + 1] - goodC[i][low];
                }
            }
        }
        return count;
    }

    private static long[] toLong(int[] p) {
        return new long[] {p[0], p[1]};
    }

    private static long cross(long[] o, long[] p, long[] q) {
        return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0]);
    }

    // apex에서 first 방향부터 last 방향으로 각도가 커지는 순서의 핀 번호
    private static int[] angularOrder(long[] apex, long[] first, long[] last, long[][] pins) {
        int sign = cross(apex, first, last) > 0 ? 1 : -1;
        Integer[] order = new Integer[pins.length];
        for (int i = 0; i < pins.length; i++) {
            order[i] = i;
        }
        Arrays.sort(order, (p, q) -> -sign * Long.signum(cross(apex, pins[p], pins[q])));
        int[] result = new int[pins.length];
        for (int i = 0; i < pins.length; i++) {
            result[i] = order[i];
        }
        return result;
    }

    private static int[] ranks(int[] order) {
        int[] rank = new int[order.length];
        for (int r = 0; r < order.length; r++) {
            rank[order[r]] = r;
        }
        return rank;
    }
}
