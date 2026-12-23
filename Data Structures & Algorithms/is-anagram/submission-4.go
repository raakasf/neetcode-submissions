func isAnagram(s string, t string) bool {
    if len(s) != len(t) {
        return false
    }
    
    counts := make(map[rune]int)

    for _, x := range s {
        counts[x]++
    }

    for _, x := range t {
        _, ok := counts[x]
        if ok {
            counts[x]--
        }
        if counts[x] == 0 {
            delete(counts, x)
        }
    }
    return len(counts) == 0
}
