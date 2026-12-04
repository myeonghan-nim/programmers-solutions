public class Solution {
    private static final String FRIENDS = "ACFJMNRT";

    public int solution(int n, String[] data) {
        // 8명이 서는 순서 8!(40320)가지를 모두 만들어 보고, 조건을 전부 만족하는 순서만 센다.
        // 시간 복잡도: O(8! * n)
        return countLineups(0, new int[8], new boolean[8], data);
    }

    // positions[i]는 FRIENDS의 i번째 프렌즈가 선 자리다.
    private int countLineups(int friend, int[] positions, boolean[] used, String[] data) {
        if (friend == 8) {
            return satisfiesAll(positions, data) ? 1 : 0;
        }

        int count = 0;
        for (int position = 0; position < 8; position++) {
            if (used[position]) {
                continue;
            }
            used[position] = true;
            positions[friend] = position;
            count += countLineups(friend + 1, positions, used, data);
            used[position] = false;
        }
        return count;
    }

    private boolean satisfiesAll(int[] positions, String[] data) {
        for (String condition : data) {
            // 조건은 "N~F=0" 꼴이고, 간격은 두 프렌즈 사이에 선 다른 프렌즈의 수라서 자리 차이에서 1을 뺀다.
            int first = positions[FRIENDS.indexOf(condition.charAt(0))];
            int second = positions[FRIENDS.indexOf(condition.charAt(2))];
            int gap = Math.abs(first - second) - 1;
            int target = condition.charAt(4) - '0';

            boolean satisfied;
            switch (condition.charAt(3)) {
                case '=':
                    satisfied = gap == target;
                    break;
                case '<':
                    satisfied = gap < target;
                    break;
                default:
                    satisfied = gap > target;
            }
            if (!satisfied) {
                return false;
            }
        }
        return true;
    }
}
