import java.util.ArrayList;
import java.util.List;

class Solution {
    public int[] solution(int[] progresses, int[] speeds) {
        // 기능마다 완료까지 걸리는 날을 구한 뒤 앞에서부터 묶는다. 뒤 기능이 묶음 첫 기능의 배포일 안에 끝나면 같은 날 함께 배포되고, 더 늦으면 새 묶음을 시작한다.
        // 시간 복잡도: O(n)
        List<Integer> batches = new ArrayList<>();

        List<Integer> completed = new ArrayList<>();
        for (int i = 0; i < progresses.length; i++) {
            int remaining = 100 - progresses[i];
            int days = (remaining + speeds[i] - 1) / speeds[i];
            completed.add(days);
        }

        int deploymentDay = -1;
        int batchSize = 0;

        for (int i = 0; i < progresses.length; i++) {
            int remaining = 100 - progresses[i];
            int days = (remaining + speeds[i] - 1) / speeds[i];

            if (batchSize == 0) {
                deploymentDay = days;
                batchSize = 1;
            } else if (days <= deploymentDay) {
                batchSize++;
            } else {
                batches.add(batchSize);
                deploymentDay = days;
                batchSize = 1;
            }
        }

        if (batchSize > 0) {
            batches.add(batchSize);
        }

        int[] answer = new int[batches.size()];
        for (int i = 0; i < batches.size(); i++) {
            answer[i] = batches.get(i);
        }
        return answer;
    }
}
