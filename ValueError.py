#%%
def calculate_average(scores):
    if len(scores) == 0:
        raise ValueError("List Is Empty !")
    return sum(scores) / len(scores)
try:
    grades = []
    print(calculate_average(grades))
except ValueError as err:
    print(f"Error : {err}")
# %%
