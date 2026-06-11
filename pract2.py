previus_num = 0 



for current_num in range(10):
    suma = current_num + previus_num
    print (f'Current Number: {current_num} Previous Number: {previus_num} Sum: {suma}')
    previus_num = current_num
    