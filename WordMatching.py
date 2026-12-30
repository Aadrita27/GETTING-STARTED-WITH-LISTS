def matchwords(words):
    ctr=0
    lst=[]
    for word in words:
        if len(word)>1 and word[0]==word[-1]:
            ctr+=1
            lst.append(word)
    print("Matching words:", lst)
    return ctr        

COUNT=matchwords(['sjs','22234','abca','dovjkd','8493','sds','aabbccddeeff','sdsds'])
print("Total number of words whose first and last characters are the same:", COUNT)