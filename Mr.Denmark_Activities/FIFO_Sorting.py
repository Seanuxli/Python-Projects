Names = {
    'Benny',
    'Blake',
    'Cristian',
    'Abuel',
    'Lady',
    'Eric',
    'James',
    'Gonta',
}

def search():
    while True:
        search = input("Search: ")
        found = False
        new=+ 1
        for name in Names:
            if search in name:
                print(f"Found: {name}")
                found = True
        if found:
            break
        else:
            print(f"{search} Not Found. Try again.")
search()