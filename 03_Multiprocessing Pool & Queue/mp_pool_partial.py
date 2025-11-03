from multiprocessing import Pool, cpu_count
from functools import partial

def power(y, c, x):
    return x ** y + c

def main():
    x = [1, 2, 3]

    y = 5
    c = 15
    
    num_cpu_available = cpu_count()
    print(f'num_cpu_available: {num_cpu_available}')

    partial_function = partial(power, y, c)

    with Pool(num_cpu_available - 1) as mp_pool:
        result = mp_pool.map(partial_function, x, c)

    print(result)

if __name__ == '__main__':
    main()