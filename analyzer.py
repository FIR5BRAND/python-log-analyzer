import os
import datetime

# File paths 
log_file = "logs/app2_log.txt"
report_file = "output/report.txt"

# Date
today_date = datetime.date.today()

#counters
info_count = 0
error_count = 0
warning_count = 0
success_count = 0
total_line_count = 0

# Read log file
with open(log_file, "r") as file:
    for line in file:
        total_line_count += 1

        if "INFO" in line:
            info_count += 1
        elif "WARNING" in line:
            warning_count += 1
        elif "SUCCESS" in line:
            success_count += 1
        elif "ERROR" in line:
            error_count += 1

# Display summary
print("===== Log Analysis Report =====")
print(f"Total Log Entries : {total_line_count}")
print(f"SUCCESS           : {success_count}")
print(f"INFO              : {info_count}")
print(f"WARNING           : {warning_count}")
print(f"ERROR             : {error_count}")

# Save report
with open(report_file, "w") as report:
    report.write(f"===== Log Analysis Report for {today_date} =====\n")
    report.write(f"SUCCESS           : {success_count}\n")
    report.write(f"INFO              : {info_count}\n")
    report.write(f"WARNING           : {warning_count}\n")
    report.write(f"ERROR             : {error_count}\n")

print("Report saved successfully in output/report.txt")

