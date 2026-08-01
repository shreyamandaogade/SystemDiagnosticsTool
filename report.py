def save_report(system, cpu, memory, disk, network, suggestions):
    with open("system_report.txt", "w") as file:
        file.write("Adaptive CLI System Diagnostics Report\n")
        file.write("====================================\n\n")

        file.write("SYSTEM INFORMATION\n")
        for k, v in system.items():
            file.write(f"{k}: {v}\n")

        file.write("\nCPU INFORMATION\n")
        for k, v in cpu.items():
            file.write(f"{k}: {v}\n")

        file.write("\nMEMORY INFORMATION\n")
        for k, v in memory.items():
            file.write(f"{k}: {v}\n")

        file.write("\nDISK INFORMATION\n")
        for k, v in disk.items():
            file.write(f"{k}: {v}\n")

        file.write("\nNETWORK INFORMATION\n")
        for k, v in network.items():
            file.write(f"{k}: {v}\n")

        file.write("\nSYSTEM SUGGESTIONS\n")
        for s in suggestions:
            file.write(f"- {s}\n")

    print("\nReport saved as system_report.txt")