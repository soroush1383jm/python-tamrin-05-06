#%%
at = 3
while at > 0:
    name = input(f"enter file name (attempts = {at}): ")
    try:
        with open(name, "r") as f:
            print(f.read())
            break

    except FileNotFoundError:
        print(f"File dosen't find ! (attempts = {at})")
        at -= 1

else:
    print("You failed !! ")
# %%
