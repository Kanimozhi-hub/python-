
def filter_log_entries(filename):
    """Yield only ERROR and WARNING lines from the log file."""
    with open(filename, "r") as file:
        for line in file:
            if "ERROR" in line or "WARNING" in line:
                yield line.strip()



if __name__ == "__main__":
    INFO: Server started successfully
INFO: User logged in
WARNING: High memory usage detected
ERROR: Database connection failed
INFO: Scheduled job executed
WARNING: Disk space running low
ERROR: User authentication failed
INFO: Request processed successfully
INFO: Backup completed
ERROR: File not found
