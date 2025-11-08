import matplotlib.pyplot as plt
categories=["Maths",'Physics',"Science","English"]
scores=[88,93,80,75]
plt.bar(categories,scores,color="blue")
plt.xlabel("subjects")
plt.ylabel("scores")
plt.title("Exam scores by subjects")
plt.grid()
plt.show()

