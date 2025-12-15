import csv
import collector

def export_csv():
    with open("Syswatch.csv", "w") as csvfile:
        fieldname = ["timestamp", "hostname", "cpu_percent", "mem_total_gb", "mem_percent", "disk_root_percent"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldname)
        writer.writeheader()
        telemetries_sys = collector.collecter_info_systeme()
        telemetries_cpu = collector.h
        #writer.writerows()
export_csv()