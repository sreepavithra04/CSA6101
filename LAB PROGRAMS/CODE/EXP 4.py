import socket

def dns_lookup(domain):
    print("\nDNS RECONNAISSANCE REPORT")
    print("Target Domain:",domain)

    try:
        result=socket.gethostbyname_ex(domain)
        print("\nHostname:",result[0])
        print("\nAliases:")

        if result[1]:
            for alias in result[1]:
                print("-",alias)
        else:
            print("No aliases found.")

        print("\nIP Addresses:")
        for ip in result[2]:
            print("-",ip)

        print("\nDNS Lookup Completed Successfully.")

    except socket.gaierror:
        print("DNS lookup failed.")
        print("Check domain name or network connection.")

domain=input("Enter domain name: ")
dns_lookup(domain)
