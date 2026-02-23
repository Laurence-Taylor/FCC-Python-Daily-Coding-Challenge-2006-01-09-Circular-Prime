import math

def is_circular_prime(n):
    # create an empthy list to store the possible values
    rotated_n_list = []
    # convert the number to a string
    str_n = str(n)
    # for each digit
    for i in range(0,len(str_n)):
        # rotate the digit and make it an integer
        rot = int(str_n[-i:] + str_n[:-i])
        #print(rot)
        # add each numbre to the list of rotated numbers
        rotated_n_list.append(int(rot))
    # check if each number is prime
    for number in rotated_n_list:
        for i in range(2,int(math.sqrt(number)+1)):
            if (number%i) == 0:
                return False
    return True

if __name__ == '__main__':
    print(is_circular_prime(197))
    print('---------')
    print(is_circular_prime(23))
    print('---------')
    print(is_circular_prime(13))
    print('---------')
    print(is_circular_prime(89))
    print('---------')
    print(is_circular_prime(1193))
    print('---------')