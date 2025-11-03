from multiprocessing import Pool, cpu_count

def power(x, y):
    return x ** y

def main():
    x = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    y = 10

    num_cpu_available = cpu_count()
    print(f'num_cpu_available: {num_cpu_available}')

    with Pool(num_cpu_available - 1) as mp_pool:
        result = mp_pool.map(power, x, y)
    # result = []
    # for i in x:
    #     r = power(i, y)
    #     result.append(r)

    print(result)

if __name__ == '__main__':
    main()