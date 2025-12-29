import random
words=["apple","stone","train","peach","beach","fruit","shock","smite","knock","punch"]
word=words[random.randint(0,len(words)-1)]
attempts=6
while attempts>0:
    user_word=input()
    if len(user_word)!=5:
        print("enter a 5 letter word")