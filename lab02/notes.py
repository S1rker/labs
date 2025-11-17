import random

def main():
    random.seed(5)
    random.randrange(10,31,5)
    thing = random.uniform(4, 8)
    print(thing)


if __name__ == '__main__':
    main()