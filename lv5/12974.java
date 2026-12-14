import java.util.Arrays;

class Solution {
    private long[] ys;  // 압축한 y 좌표, 칸 k는 [ys[k], ys[k+1]]
    private int[] cover;  // 노드 구간 전체를 덮는 직사각형 수
    private long[] covered;  // 노드 구간에서 덮인 길이

    public long solution(int[][] rectangles) {
        // x 방향으로 쓸며 직사각형의 왼쪽 변에서 y 구간을 덮고 오른쪽 변에서 걷어 내고, 이벤트 사이마다 덮인 y 길이 × x 간격을 더한다. 덮인 길이는 y 좌표를 압축한 세그먼트 트리로 관리한다.
        // 시간 복잡도: O(N log N)
        int n = rectangles.length;
        long[] allY = new long[2 * n];
        for (int i = 0; i < n; i++) {
            allY[2 * i] = rectangles[i][1];
            allY[2 * i + 1] = rectangles[i][3];
        }
        Arrays.sort(allY);
        int unique = 0;
        for (int i = 0; i < allY.length; i++) {
            if (i == 0 || allY[i] != allY[i - 1]) {
                allY[unique++] = allY[i];
            }
        }
        ys = Arrays.copyOf(allY, unique);
        int cells = unique - 1;
        cover = new int[4 * cells];
        covered = new long[4 * cells];

        // 이벤트: {x, 덮임 변화(+1 또는 -1), y1, y2}
        int[][] events = new int[2 * n][];
        for (int i = 0; i < n; i++) {
            int[] r = rectangles[i];
            events[2 * i] = new int[] {r[0], 1, r[1], r[3]};
            events[2 * i + 1] = new int[] {r[2], -1, r[1], r[3]};
        }
        Arrays.sort(events, (p, q) -> Integer.compare(p[0], q[0]));

        long area = 0;
        long previousX = events[0][0];
        for (int[] e : events) {
            area += covered[1] * (e[0] - previousX);
            previousX = e[0];
            int from = Arrays.binarySearch(ys, e[2]);
            int to = Arrays.binarySearch(ys, e[3]);
            update(1, 0, cells, from, to, e[1]);
        }
        return area;
    }

    // 노드가 맡은 좌표 구간 [ys[left], ys[right]]에서 [ys[from], ys[to]]의 덮임을 delta만큼 바꾼다
    private void update(int node, int left, int right, int from, int to, int delta) {
        if (to <= left || right <= from) {
            return;
        }
        if (from <= left && right <= to) {
            cover[node] += delta;
        } else {
            int mid = (left + right) / 2;
            update(2 * node, left, mid, from, to, delta);
            update(2 * node + 1, mid, right, from, to, delta);
        }
        if (cover[node] > 0) {
            covered[node] = ys[right] - ys[left];
        } else if (right - left == 1) {
            covered[node] = 0;
        } else {
            covered[node] = covered[2 * node] + covered[2 * node + 1];
        }
    }
}
