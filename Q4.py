time = input('Enter time (FORMAT - HH:MM)')

hour =int( time.split(':')[0])
min = int(time.split(':')[1])

hour_hand = (30*hour) + (0.5*min)

min_hand = (6*min)
if min_hand>hour_hand:
    total = min_hand - hour_hand

    # print(min_hand - hour_hand)
else:
    total = hour_hand - min_hand 
    # print(hour_hand - min_hand)

if(total>180):
    print(360-total)
else:
    print(total)

