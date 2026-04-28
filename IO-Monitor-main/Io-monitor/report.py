def generate_report(syscalls):
    print("\n===== SYSTEM CALL ANALYSIS REPORT =====\n")

    # Top time-consuming syscalls
    top = sorted(syscalls, key=lambda x: x["time"], reverse=True)[:5]

    print("Top Time-Consuming System Calls:")
    for s in top:
        print(f"{s['name']} → {s['time']} sec ({s['percent']}%)")

    print("\n--- Insights ---")

    for s in syscalls:
        if s["name"] == "read" and s["calls"] > 50:
            print("⚠️ Too many read() calls → Use buffering")

        if s["name"] == "write" and s["calls"] > 50:
            print("⚠️ Too many write() calls → Batch writes")

        if s["name"] == "poll" or s["name"] == "select":
            print("⚠️ Possible blocking I/O detected")

    print("\n======================================\n")