name_of_customer = input('What is your name? ')
prompt = "How many scoops of ice cream do you want? "
scoops_of_icecream = int(input(prompt))

if scoops_of_icecream == 0:
    print('Dont you want any ice cream?')
    print('We have lots of premium flavors at a reasonable price.')
elif scoops_of_icecream == 1:
    print('One scoop of ice cream coming for', name_of_customer)
elif scoops_of_icecream == 2:
    print('Yay, two scoops of ice cream coming right up for', name_of_customer)
elif scoops_of_icecream >= 3:
    print('Wow thats a lot of ice cream. Coming right up for', name_of_customer)
else:
    print('Sorry I cannot give you negetive scoops of ice cream.')