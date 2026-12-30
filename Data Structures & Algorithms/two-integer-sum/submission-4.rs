use std::collections::HashMap;

impl Solution {
    pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32> {
        let mut res_map = HashMap::new();

        for (i, &n) in nums.iter().enumerate() {
            let res = target - n;

            if let Some(&prev_idx) = res_map.get(&res){
                return vec![prev_idx as i32, i as i32]
            } else {
                res_map.insert(n, i);
            }
        }

        vec![]
    }
}
