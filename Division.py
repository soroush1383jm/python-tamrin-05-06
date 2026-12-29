#%%
try:
    a = float(input("enter first number : "))
    b = float(input("enter second number : "))

    print(f"Division {a} / {b} == {a / b}")

except ValueError:
    print("ENTER JUST NUMBER !!!")

except ZeroDivisionError:
    print("DON'T ENTER ZERO !!!")
# %%

