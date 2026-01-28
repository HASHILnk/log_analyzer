def read_log(file_path):
    with open(file_path,"r") as file:
     for line in file:
        yield line.strip()


def parse_line(line):
    parts = line.split()
    ip = parts[0]             
    method = parts[5].strip('"') 
    url = parts[6]              
    status = parts[8]           
    return ip, method, url, status

from collections import Counter

def analyze(file_path):
    ips = Counter()
    methods = Counter()
    urls = Counter()
    status_codes = Counter()

    for line in read_log(file_path):
        ip, method, url, status = parse_line(line)
        ips[ip] += 1
        methods[method] += 1
        urls[url] += 1
        status_codes[status] += 1
    return ips, methods, urls, status_codes
   

def print_report(ips, methods, urls, status_codes):
    print("\n=== LOG REPORT ===")
    print(f"Total Requests: {sum(ips.values())}")

    print("\nUnique IPs:", len(ips))
    print(ips)

    print("\nHTTP Methods:", methods)
    print("\nStatus Codes:", status_codes)
    print("\nTop URLs:", urls)

if __name__ == "__main__":
    ips, methods, urls, status_codes = analyze("access.log")
    print_report(ips, methods, urls, status_codes)
