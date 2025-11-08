import matplotlib.pyplot as plt
days=["Mon","Tue","Wed","Thur","Fri","Sat","Sun"]
visits=[250,270,300,280,350,400,420]
plt.plot(days,visits)
plt.title("Website Traffic Over a Week")
plt.xlabel("Days of the Week")
plt.ylabel("Number of Visitors")
plt.plot(days,visits,color="red",linestyle="--",linewidth=2)
plt.title("Website Traffic Over a Week")
plt.xlabel("Days of the Week")
plt.ylabel("Number of Visitors")

plt.plot(days,visits,color="blue",linestyle="--",marker="o")
plt.title("Website Traffic Over a Week")
plt.xlabel("Days of the Week")
plt.ylabel("Number of Visitors")

visits_b=[200,230,250,220,300,320,330]
plt.plot(days,visits,lable="Website A",color="purple",marker="o")
plt.plot(days,visits_b,lable="Website B",color="orange",marker="o")
plt.title("Website Traffic Comparison")
plt.xlabel("Days")
plt.ylabel("Number of Visitors")
plt.legend()
plt.show()