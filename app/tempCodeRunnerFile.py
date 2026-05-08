def reducer(a: list, b: int | None) -> list:
            if b is not None:
                return a + [b]
            return a


for i in range(6):
    result = reducer([1, 2], i)
    print(i)
    print(result)
    
print(result)