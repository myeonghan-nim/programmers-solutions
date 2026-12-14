import java.util.HashMap;
import java.util.Map;

class Solution {
    public int solution(String[][] clothes) {
        // 종류마다 그 종류의 옷 중 하나를 입거나 안 입는 (개수 + 1)가지가 있으므로 모두 곱하고, 아무것도 안 입는 경우 하나를 뺀다.
        // 시간 복잡도: O(len(clothes))
        Map<String, Integer> countByCategory = new HashMap<>();

        for (String[] clothing : clothes) {
            String category = clothing[1];
            int count = countByCategory.getOrDefault(category, 0);
            countByCategory.put(category, count + 1);
        }

        int combinations = 1;
        for (int count : countByCategory.values()) {
            combinations *= count + 1;
        }

        return combinations - 1;
    }
}
