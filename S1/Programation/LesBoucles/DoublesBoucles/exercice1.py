table = int(input("Quelle table ? "))
while table != -1:
    for i in range(0,10):
        print(f"{i} x {table} = {i*table}")
    table = int(input("Quelle table ? "))