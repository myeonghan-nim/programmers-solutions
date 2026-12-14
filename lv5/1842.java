import java.util.Arrays;
import java.util.HashMap;
import java.util.Map;

class Solution {
    private static final long MOD = 1_000_000_007L;

    public int[] solution(int n, int[][] point, int[][] query) {
        // u = x - y면 A 다음 B의 조건은 u_A = u_B - k_B, x_B - k_B < x_A < x_B다. S부터의 경로 수 f와 E까지의 g를 키별 펜윅 트리로 구하면, P 삭제는 전체 - f·g, Q 추가는 전체 + (앞 점 f 합)·(뒤 점 g 합)이다.
        // 시간 복잡도: O((n + q) log n) (q는 쿼리 수)
        n = point.length;  // 채점 데이터의 n이 실제 점 개수와 다를 수 있어 배열 길이를 쓴다
        long[] x = new long[n], y = new long[n], k = new long[n], u = new long[n];
        int start = 0, end = 0;
        Map<Long, Integer> indexOfX = new HashMap<>();  // x 좌표는 모두 다르다
        for (int i = 0; i < n; i++) {
            x[i] = point[i][0];
            y[i] = point[i][1];
            k[i] = point[i][2];
            u[i] = x[i] - y[i];
            indexOfX.put(x[i], i);
            if (x[i] < x[start]) {
                start = i;
            }
            if (x[i] > x[end]) {
                end = i;
            }
        }

        // 앞 점 후보: (u, x) 순서. 뒤 점 후보(k > 0인 점만): (u - k, x - k) 순서와 (u - k, x) 순서
        Keys before = new Keys(n, null);
        Keys afterByStart = new Keys(n, k);
        Keys afterByX = new Keys(n, k);
        afterByStart.sortBy(subtract(u, k), subtract(x, k));
        afterByX.sortBy(subtract(u, k), x);
        before.sortBy(u, x);

        Integer[] byX = new Integer[n];
        for (int i = 0; i < n; i++) {
            byX[i] = i;
        }
        Arrays.sort(byX, (p, q) -> Long.compare(x[p], x[q]));

        long[] f = new long[n];
        Fenwick fromStart = new Fenwick(n);
        for (int i : byX) {
            if (i == start) {
                f[i] = 1;
            } else {
                f[i] = fromStart.sum(before.lowerBound(u[i] - k[i], x[i] - k[i] + 1), before.lowerBound(u[i] - k[i], x[i]));
            }
            fromStart.add(before.positionOf[i], f[i]);
        }

        long[] g = new long[n];
        Fenwick toEnd = new Fenwick(afterByStart.size);
        for (int idx = n - 1; idx >= 0; idx--) {
            int i = byX[idx];
            if (i == end) {
                g[i] = 1;
            } else {
                g[i] = toEnd.sum(afterByStart.lowerBound(u[i], Long.MIN_VALUE), afterByStart.lowerBound(u[i], x[i]));
            }
            if (afterByStart.positionOf[i] >= 0) {
                toEnd.add(afterByStart.positionOf[i], g[i]);
            }
        }

        long total = f[end];
        long[] prefixF = before.prefixSums(f);
        long[] prefixGByStart = afterByStart.prefixSums(g);
        long[] prefixGByX = afterByX.prefixSums(g);

        int[] answer = new int[query.length + 1];
        answer[0] = (int) total;
        for (int q = 0; q < query.length; q++) {
            long qx = query[q][1], qy = query[q][2];
            if (query[q][0] == 1) {
                Integer found = indexOfX.get(qx);
                if (found == null) {
                    answer[q + 1] = (int) total;  // 없는 점을 지우는 입력은 변화가 없는 것으로 본다
                    continue;
                }
                int i = found;
                answer[q + 1] = i == start || i == end ? 0 : (int) (((total - f[i] * g[i] % MOD) % MOD + MOD) % MOD);
                continue;
            }
            long qk = query[q][3];  // 삭제 행은 이 칸이 없을 수 있어 추가 쿼리에서만 읽는다
            long qu = qx - qy;
            // Q 앞에 올 점: u = qu - qk, qx - qk < x < qx
            long into = rangeSum(prefixF, before.lowerBound(qu - qk, qx - qk + 1), before.lowerBound(qu - qk, qx));
            // Q 뒤에 올 점 B: u_B - k_B = qu, x_B - k_B < qx < x_B (시작이 qx보다 앞인 것 - 끝까지 qx보다 앞인 것)
            long out = rangeSum(prefixGByStart, afterByStart.lowerBound(qu, Long.MIN_VALUE), afterByStart.lowerBound(qu, qx))
                    - rangeSum(prefixGByX, afterByX.lowerBound(qu, Long.MIN_VALUE), afterByX.lowerBound(qu, qx));
            out = (out % MOD + MOD) % MOD;
            answer[q + 1] = (int) ((total + into * out) % MOD);
        }
        return answer;
    }

    private static long rangeSum(long[] prefix, int from, int to) {
        return from >= to ? 0 : ((prefix[to] - prefix[from]) % MOD + MOD) % MOD;
    }

    private static long[] subtract(long[] a, long[] b) {
        long[] result = new long[a.length];
        for (int i = 0; i < a.length; i++) {
            result[i] = a[i] - b[i];
        }
        return result;
    }

    // 점들을 (첫째 키, 둘째 키) 순으로 정렬해 두고, 같은 첫째 키 안에서 둘째 키로 이분 탐색한다
    private static class Keys {
        int size;
        int[] order;
        int[] positionOf;  // 점 i의 정렬 위치 (빠진 점은 -1)
        long[] first, second;

        // positive가 주어지면 positive[i] > 0인 점만 담는다
        Keys(int n, long[] positive) {
            positionOf = new int[n];
            int count = 0;
            for (int i = 0; i < n; i++) {
                if (positive == null || positive[i] > 0) {
                    count++;
                }
            }
            order = new int[count];
            size = 0;
            for (int i = 0; i < n; i++) {
                positionOf[i] = -1;
                if (positive == null || positive[i] > 0) {
                    order[size++] = i;
                }
            }
        }

        void sortBy(long[] firstKey, long[] secondKey) {
            Integer[] boxed = new Integer[size];
            for (int p = 0; p < size; p++) {
                boxed[p] = order[p];
            }
            Arrays.sort(boxed, (p, q) -> firstKey[p] != firstKey[q] ? Long.compare(firstKey[p], firstKey[q]) : Long.compare(secondKey[p], secondKey[q]));
            first = new long[size];
            second = new long[size];
            for (int p = 0; p < size; p++) {
                order[p] = boxed[p];
                positionOf[order[p]] = p;
                first[p] = firstKey[order[p]];
                second[p] = secondKey[order[p]];
            }
        }

        // (a, b) 이상인 첫 위치
        int lowerBound(long a, long b) {
            int low = 0, high = size;
            while (low < high) {
                int mid = (low + high) >>> 1;
                if (first[mid] < a || (first[mid] == a && second[mid] < b)) {
                    low = mid + 1;
                } else {
                    high = mid;
                }
            }
            return low;
        }

        long[] prefixSums(long[] values) {
            long[] prefix = new long[size + 1];
            for (int p = 0; p < size; p++) {
                prefix[p + 1] = (prefix[p] + values[order[p]]) % MOD;
            }
            return prefix;
        }
    }

    private static class Fenwick {
        long[] tree;

        Fenwick(int size) {
            tree = new long[size + 1];
        }

        void add(int position, long value) {
            for (int i = position + 1; i < tree.length; i += i & -i) {
                tree[i] = (tree[i] + value) % MOD;
            }
        }

        long prefix(int count) {
            long result = 0;
            for (int i = count; i > 0; i -= i & -i) {
                result += tree[i];
            }
            return result % MOD;
        }

        // [from, to) 구간 합
        long sum(int from, int to) {
            return from >= to ? 0 : ((prefix(to) - prefix(from)) % MOD + MOD) % MOD;
        }
    }
}
