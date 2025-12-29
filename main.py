import random
words=["apple","stone","train","peach","beach","fruit","shock","smite","knock","punch"]
word=words[random.randint(0,len(words)-1)]
attempts=6
while attempts>0:
    user_word=list(input("enter the word: "))
    if len(user_word)!=5:
        print("enter a 5 letter word")
    else:
        attempts=attempts-1
        result=["","","","",""]
        for i in range(len(user_word)):
            if user_word[i]==word[i]:
                result[i]="["+user_word[i]+"]"
            elif user_word[i] in word:
                result[i]="("+user_word[i]+")"
            else:
                result[i]=user_word[i]
        print("result: ",result)