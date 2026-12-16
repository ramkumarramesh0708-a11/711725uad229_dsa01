def is_anagram(s, t):
    if len(s) != len(t):
        return False

    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1

    for ch in t:
        if count.get(ch, 0) == 0:
            return False      # letter missing or used too many times
        count[ch] -= 1

    return True


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))