def analyze_output(output):
    lines = output.split("\n")

    syscalls = []

    for line in lines:
        parts = line.split()
        if len(parts) >= 5:
            try:
                percent = float(parts[0])
                seconds = float(parts[1])
                calls = int(parts[3])
                syscall = parts[-1]

                syscalls.append({
                    "name": syscall,
                    "time": seconds,
                    "calls": calls,
                    "percent": percent
                })
            except:
                continue

    return syscalls