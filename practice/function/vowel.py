# Count vowels in a string

def vowel(s):
    count=0
    for i in s:
        if i.isdigit():
            count+=1
    return count
s=input("enter a string ")
print("digits ", vowel(s))