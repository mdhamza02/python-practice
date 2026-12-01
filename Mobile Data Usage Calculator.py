browsing = int(input("Enter browsing data (MB): "))
video = int(input("Enter video streaming data (MB): "))
online_class = int(input("Enter online class data (MB): "))
total_data = browsing + video + online_class
daily_limit = 2000
remaining_data = daily_limit - total_data
print("\nTotal Data Used:", total_data, "MB")
print("Remaining Data:", remaining_data, "MB")
