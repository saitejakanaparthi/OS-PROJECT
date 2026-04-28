from monitor import monitor_process
from analyzer import analyze_output
from report import generate_report

if __name__ == "__main__":
    command = input("Enter command: ")

    output = monitor_process(command)

    if output:
        syscalls = analyze_output(output)
        generate_report(syscalls)