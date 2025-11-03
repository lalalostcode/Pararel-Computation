""""Searching a value in list"""
from multiprocessing import Process, Queue

def square(x, queue):
    y = x ** 2
    queue.put(y)


def main():
    x_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    queue = Queue()
    processes = []
    for i in range(len(x_list)):
        p = Process(target=square, args=(x_list[i], queue))
        processes.append(p)
    
    for p in processes:
        p.start()

    for p in processes:
        p.join()
    
    queue.put('DONE')

    result = []
    while True:
        v = queue.get()
        if v == 'DONE':
            break
        result.append(v)
    print(f'result: {result}')

if __name__ == '__main__':
    main()