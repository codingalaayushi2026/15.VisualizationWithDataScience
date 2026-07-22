import matplotlib.pyplot as plt

blood_sugar_men = [113,85,90,150,149,88,93,115,135,80,77,82,129]
blood_sugar_women = [67,98,89,120,133,150,84,69,89,79,120,112,100]

plt.figure(figsize=(8,5))

plt.hist([blood_sugar_men, blood_sugar_women],
         bins=[80,100,125,150],
         color=['green','red'],
         label=['Men','Women'],
         orientation='horizontal',
         rwidth=0.9)

plt.xlabel("Number of Patients")
plt.ylabel("Blood Sugar Range")
plt.title("Blood Sugar Level Chart")
plt.legend()

plt.show()