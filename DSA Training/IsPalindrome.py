def IsPalindrome(strng):
    if len(strng)==0:
        return True
    if strng[0] != strng[len(strng)-1]:
        return False
    return IsPalindrome(strng[1:-1])
print(IsPalindrome('racecar'))