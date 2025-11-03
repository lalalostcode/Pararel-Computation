from multiprocessing import Pool, cpu_count

def power(x, y):
    return x ** y

def main():
    x = [1, 2, 3]
    y = [5 , 6, 7]

    process_list = [] # --> [(1, 5), (2, 6), (3, 7)]

    for i in range(len(x)):
        process_list.append((x[i], y[i]))
    
    print(f'list used as input: {process_list}')
    
    num_cpu_available = cpu_count()
    print(f'num_cpu_available: {num_cpu_available}')


    with Pool(num_cpu_available - 1) as mp_pool:
        result = mp_pool.starmap(power, process_list)

    print(result)

if __name__ == '__main__':
    main()