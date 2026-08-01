def analyze_system(cpu, memory, disk):
    suggestions = []

    if cpu["CPU Usage"] > 80:
        suggestions.append("High CPU usage detected. Close unnecessary applications.")

    if memory["RAM Usage (%)"] > 80:
        suggestions.append("High RAM usage detected. Consider restarting memory-intensive programs.")

    if disk["Disk Usage (%)"] > 90:
        suggestions.append("Disk space is critically low. Delete temporary or unused files.")

    if not suggestions:
        suggestions.append("System is running normally.")

    return suggestions