import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Define dimensions of the box and number of digits (must be a cube)
axis_min = -5.0
axis_max = 5.0
box_length = axis_max - axis_min
n_total = 1000 # total number of digits

# Displace an initial set of n points on a grid in xyz space 
num = int(np.cbrt(n_total))
delta_box = box_length/(2*num)
x = np.linspace(axis_min+delta_box,axis_max-delta_box,num)
y = np.linspace(axis_min+delta_box,axis_max-delta_box,num)
z = np.linspace(axis_min+delta_box,axis_max-delta_box,num)
xs, ys, zs = np.meshgrid(x, y, z)

x_new = xs.reshape(-1, 1)
y_new = ys.reshape(-1, 1)
z_new = zs.reshape(-1, 1)

# rotate cube so digits read intuitively
def rotate_90deg_y_counterclockwise(x, y, z):
    # Ensure numpy arrays
    x = np.asarray(x)
    y = np.asarray(y)
    z = np.asarray(z)
    
    # Apply transformation
    x_rot = z
    y_rot = y
    z_rot = -x
    
    return x_rot, y_rot, z_rot

# Usage
x_init, y_init, z_init = rotate_90deg_y_counterclockwise(x_new, y_new, z_new)

# 1000 digits of pi
digits = '1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679821480865132823066470938446095505822317253594081284811174502841027019385211055596446229489549303819644288109756659334461284756482337867831652712019091456485669234603486104543266482133936072602491412737245870066063155881748815209209628292540917153643678925903600113305305488204665213841469519415116094330572703657595919530921861173819326117931051185480744623799627495673518857527248912279381830119491298336733624406566430860213949463952247371907021798609437027705392171762931767523846748184676694051320005681271452635608277857713427577896091736371787214684409012249534301465495853710507922796892589235420199561121290219608640344181598136297747713099605187072113499999983729780499510597317328160963185950244594553469083026425223082533446850352619311881710100031378387528865875332083814206171776691473035982534904287554687311595628638823537875937519577818577805321712268066130019278766111959092164201989'

# get indices of numbers 0-9
digit_0_indices = []
for i in range(len(digits)):
    if digits[i] == '0':
        digit_0_indices.append(i)
        
digit_1_indices = []
for i in range(len(digits)):
    if digits[i] == '1':
        digit_1_indices.append(i)

digit_2_indices = []
for i in range(len(digits)):
    if digits[i] == '2':
        digit_2_indices.append(i)

digit_3_indices = []
for i in range(len(digits)):
    if digits[i] == '3':
        digit_3_indices.append(i)

digit_4_indices = []
for i in range(len(digits)):
    if digits[i] == '4':
        digit_4_indices.append(i)

digit_5_indices = []
for i in range(len(digits)):
    if digits[i] == '5':
        digit_5_indices.append(i)

digit_6_indices = []
for i in range(len(digits)):
    if digits[i] == '6':
        digit_6_indices.append(i)

digit_7_indices = []
for i in range(len(digits)):
    if digits[i] == '7':
        digit_7_indices.append(i)

digit_8_indices = []
for i in range(len(digits)):
    if digits[i] == '8':
        digit_8_indices.append(i)

digit_9_indices = []
for i in range(len(digits)):
    if digits[i] == '9':
        digit_9_indices.append(i)
        
# check law-of-large-numbers yields about equal numbers of each digit
print(len(digit_0_indices))
print(len(digit_1_indices))
print(len(digit_2_indices))
print(len(digit_3_indices))
print(len(digit_4_indices))
print(len(digit_5_indices))
print(len(digit_6_indices))
print(len(digit_7_indices))
print(len(digit_8_indices))
print(len(digit_9_indices))

# create and plot figure
fig = plt.figure(figsize = (10,10))
ax = fig.add_subplot(111, projection = '3d')
fig.set_facecolor('lightblue')
ax.set_facecolor('lightblue')

# color-code digits however you best see fit
ax.scatter(x_init[digit_0_indices], y_init[digit_0_indices], z_init[digit_0_indices], s=100, c='black')
ax.scatter(x_init[digit_1_indices], y_init[digit_1_indices], z_init[digit_1_indices], s=100, c='white')
ax.scatter(x_init[digit_2_indices], y_init[digit_2_indices], z_init[digit_2_indices], s=100, c='blue')
ax.scatter(x_init[digit_3_indices], y_init[digit_3_indices], z_init[digit_3_indices], s=100, c='green')
ax.scatter(x_init[digit_4_indices], y_init[digit_4_indices], z_init[digit_4_indices], s=100, c='yellow')
ax.scatter(x_init[digit_5_indices], y_init[digit_5_indices], z_init[digit_5_indices], s=100, c='orange')
ax.scatter(x_init[digit_6_indices], y_init[digit_6_indices], z_init[digit_6_indices], s=100, c='red')
ax.scatter(x_init[digit_7_indices], y_init[digit_7_indices], z_init[digit_7_indices], s=100, c='teal')
ax.scatter(x_init[digit_8_indices], y_init[digit_8_indices], z_init[digit_8_indices], s=100, c='black')
ax.scatter(x_init[digit_9_indices], y_init[digit_9_indices], z_init[digit_9_indices], s=100, c='hotpink')

# fine-tune other details of the display
ax.axes.xaxis.set_ticklabels([])
ax.axes.yaxis.set_ticklabels([])
ax.axes.zaxis.set_ticklabels([])

ax.set_xticks([])
ax.set_yticks([])
ax.set_zticks([])

ax.set_xlabel(r'Ones Place $\rightarrow$', fontsize = 20)
ax.set_ylabel(r'Hundreds Place $\rightarrow$', fontsize = 20)
ax.set_zlabel(r'$\leftarrow$ Tens Place', fontsize = 20)

ax.set_title('Visualization of 1000 Digits of Pi', fontsize = 25)

plt.show()