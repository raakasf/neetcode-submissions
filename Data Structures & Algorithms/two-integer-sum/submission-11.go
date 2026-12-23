func twoSum(nums []int, target int) []int {
    diff := make(map[int]int)

    for i, x := range nums {
        diff[x] = i
    }

    for i, x := range nums {
        if j, ok := diff[target - x]; ok && j != i {
            return []int{i, j}
        }
    }
    return []int{}
}
