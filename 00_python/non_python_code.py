milk_available = True

def has_milk():
    return milk_available

def make_chai():
    print("Making chai...")
    if not has_milk():
        print("No milk! Can't make chai.")
        return
    print("Chai made successfully!")

make_chai()