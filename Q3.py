import random
print('----------------------------------------START----------------------------------------------')
attempt=0
correct=0
flag = True
while(flag):
    num = input('enter a number between 1 to 10 : ')
    if num.lower() == 'stop':
        flag = False
        break
    
    num = int(num)
    

    if num>10 or num==0:
        # num = int(input('please choose number between 1 to 10 : '))
        continue

    print('---------------------attempt : ',attempt+1,'--------------------------------------')

    generated_num = random.randint(1,100)

    if generated_num<=50:
        print('random number : ',generated_num,' Operation : ',num,' + ',generated_num,' : ')
        answer=input()
        add = num + generated_num
        if int(answer) == add:
            correct += 1
            attempt +=1
            print('Correct Answer!!')
        else:
            attempt +=1
            print('Wrong Answer!!')
            print('correct answer was ',add)
    else:
        print('random number : ',generated_num,' Operation : ',generated_num,' - ',num,' : ')
        answer1 = input()
        sub = generated_num - num
        if int(answer1) == sub:
            correct += 1
            attempt +=1
        else:
            attempt +=1
            print('correct answer was ',sub)
if attempt > 0:    
    print('attempt : ',attempt)
    print('corrected : ',correct)
    percentage = (correct/attempt)*100
    print('accuracy : ',percentage)
else:
    print('no attempt made')

print('--------------------------------------FINISH-------------------------------------------')