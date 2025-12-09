list = [0,1,1,2,3,5,8,13]
target = int(input("Enter your target"))

if target<=list[len(list)-1]:
    for i in range(len(list)):
        # print(i)
        if list[i]==target:
            print('index : ',i)
        
else:
    first=list[len(list)-2]
    second=list[len(list)-1]
    while(second<target):
        total=0
        total = first+second
        list.append(total)
        temp = second
        second = total
        first = temp

    if target in list:
        print(list)
    else:
        print('value not found')