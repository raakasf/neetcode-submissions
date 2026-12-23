func groupAnagrams(strs []string) [][]string {
    group := make(map[string][]string)

    for _, s := range strs {
        sortedS := sortString(s)
        group[sortedS] = append(group[sortedS], s)
    }

    var result[][]string
    for _, x := range group {
        result = append(result, x)
    }

    return result
}

func sortString(s string) string {
    chars := []rune(s)

    sort.Slice(chars, func(i, j int) bool {
        return chars[i] < chars[j]
    })
    return string(chars)
}