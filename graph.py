import matplotlib.pyplot as plt

# x = [1, 2, 3, 4, 5]

# y = [10, 8, 6, 4, 2]

# plt.plot(x,y)

# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.title('Line Graph')

# plt.show()
# x = [1, 2, 3, 4]

# y = [10, 20, 15, 25]

# plt.plot(x,y)

# plt.show()

# x = ['Mon', 'Tues', "Wed", "Thurs", "Fri"]
# y = [10, 15, 7, 20, 11]

# # plt.plot(x,y)
# # plt.xlabel("Day of the week")
# # plt.ylabel("Sales per day")

# # plt.title("Bakery sales")
# # plt.show()

# # plt.plot(x, y, color='color name', linestyle='line_style', linewidth=value, marker='marker symbol', label='label name')
# import matplotlib.pyplot as plt

# months = [1, 2, 3, 4]
# sales = [1000, 1500, 1200, 1800]

# plt.plot(months, sales, color='blue', linestyle='--', linewidth=2, marker='o', label='2025 sales data')
# plt.show()

months = [1, 2, 3, 4]
sales = [1000, 1500, 1200, 1800]
plt.plot(months, sales, color='green', linestyle='--', linewidth=2, marker='o', label='2025 sales data')
plt.xlabel("Month")
plt.ylabel("Sales per Month")
plt.title("Monthly sales Data Report")
plt.show()