import numpy as np 
import matplotlib.pyplot as plt 
def f_x (x):
    k=100
    return np.abs(x)**(2/3) + 0.9 * np.sin(k*x) * np.sqrt (3 - x**2)
n_steps=0.01
x = np.arange(-2,2,n_steps)
y = np.zeros(len(x))
for i in range (len(x)):
     y[i] = f_x(x[i])
     plt.plot(x, y)
     plt.xlabel("X-axis")
     plt.ylabel("Y-axis")
     plt.title("Plot of f(x)")
     plt.grid(True)
     plt.show()  
     
     
     from matplotlib import pyplot as plt 
     x_values = (1,2,3,4)
     y_values = (5,4,6,2)
     plt.scatter(x_values, y_values)
     other_x_values = (1,2,3,4)
     other_y_values = (4,2,3,9)
     plt.plot(other_x_values, other_y_values)
     plt.title("Plot of X and Y values")
     plt.xlabel("x values")
     plt.ylabel("y values")
     plt.show()
     
     
     import matplotlib.pyplot as plt 
     import numpy as np
     list_1 = (1,2,3,4,5)
     list_2 = (1,3,5,7,9,11)
     x = np.array(list_1)
     y = np.array(list_2)
     plt.plot(x,y)
     plt.show()
     
     import numpy as np
     my_list= [1,2,3,5,7]
     my_numpy_array= np.array(my_list)
     print(my_list, type(my_list))
     print(my_numpy_array, type(my_numpy_array))