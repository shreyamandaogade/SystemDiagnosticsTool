from diagnostics import *
from analyzer import analyze_system
from report import save_report

def display(title, data):
    print(f"\n{title}")
    print("-" * len(title))
    for k, v in data.items():
        print(f"{k}: {v}")

while True:
    print("\n===== Adaptive CLI System Diagnostics =====")
    print("1. System Information")
    print("2. CPU Information")
    print("3. Memory Information")
    print("4. Disk Information")
    print("5. Network Information")
    print("6. Full System Scan")
    print("7. Save Report")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display("System Information", get_system_info())

    elif choice == "2":
        display("CPU Information", get_cpu_info())

    elif choice == "3":
        display("Memory Information", get_memory_info())

    elif choice == "4":
        display("Disk Information", get_disk_info())

    elif choice == "5":
        display("Network Information", get_network_info())

    elif choice == "6":
        system = get_system_info()
        cpu = get_cpu_info()
        memory = get_memory_info()
        disk = get_disk_info()
        network = get_network_info()

        display("System Information", system)
        display("CPU Information", cpu)
        display("Memory Information", memory)
        display("Disk Information", disk)
        display("Network Information", network)

        suggestions = analyze_system(cpu, memory, disk)

        print("\nSystem Suggestions")
        print("------------------")
        for s in suggestions:
            print(f"- {s}")

    elif choice == "7":
        system = get_system_info()
        cpu = get_cpu_info()
        memory = get_memory_info()
        disk = get_disk_info()
        network = get_network_info()
        suggestions = analyze_system(cpu, memory, disk)

        save_report(system, cpu, memory, disk, network, suggestions)

    elif choice == "8":
        print("Exiting...")
        break

    else:
        print("Invalid choice!")