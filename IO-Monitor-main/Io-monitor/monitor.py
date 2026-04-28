import subprocess

def monitor_process(command):
    try:
        result = subprocess.run(
            ["strace", "-c", "-T"] + command.split(),
            stderr=subprocess.PIPE,
            text=True
        )
        return result.stderr
    except Exception as e:
        print("Error:", e)
        return None