import numpy as np
import pandas as pd

ages = np.array([25,30,22,35,28])
heights = np.array([174,191,168,178,159])
weights = np.array([69,88,65,94,57])
genders = np.array(["Male","Male","Female","Male","Female"])
education = np.array(["Bachelor","Master","PhD","Bachelor","Master"])



data = {
    "Name": ["Ali","Ahmad","Sara","Reza","Narges"],
    "Age": [25,30,22,35,28],
    "Height":[174,191,168,178,159],
    "Weight":[69,88,65,94,57],
    "Gender":["Male","Male","Female","Male","Female"],
    "Hobby":["Music","Sports","Movies","History","Travel"],
    "City":["Tehran","Shiraz","Esfahan","Tabriz","Mashhad"],
    "Education":["Bachelor","Master","PhD","Bachelor","Master"],
    "MaritalStatus":["Single","Married","Single","Married","Single"]
}

df = pd.DataFrame(data)

print("=== Pandas Results ===")

# 1 mean & median
# 1 mean & median
print("Mean Age:", df["Age"].mean())
print("Median Age:", df["Age"].median())
print("Mean Weight:", df["Weight"].mean())
print("Median Weight:", df["Weight"].median())

# 2 mode
print("Mode Height:", df["Height"].mode().tolist())
print("Mode Gender:", df["Gender"].mode().tolist())
print("Mode Education:", df["Education"].mode().tolist())

print("=== NumPy Results ===")
# 3 range
print("Range Age:", np.ptp(ages))
print("Range Height:", np.ptp(heights))
print("Range Weight:", np.ptp(weights))

# 4 variance & std
print("Variance Age:", np.var(ages, ddof=1))
print("Std Age:", np.std(ages, ddof=1))
print("Variance Height:", np.var(heights, ddof=1))
print("Std Height:", np.std(heights, ddof=1))
print("Variance Weight:", np.var(weights, ddof=1))
print("Std Weight:", np.std(weights, ddof=1))

# 5 quartiles
q_age = np.percentile(ages,[25,50,75])
q_height = np.percentile(heights,[25,50,75])
q_weight = np.percentile(weights,[25,50,75])

print("Quartiles Age:", q_age)
print("Quartiles Height:", q_height)
print("Quartiles Weight:", q_weight)

# 6 IQR
print("IQR Age:", q_age[2]-q_age[0])
print("IQR Height:", q_height[2]-q_height[0])
print("IQR Weight:", q_weight[2]-q_weight[0])
