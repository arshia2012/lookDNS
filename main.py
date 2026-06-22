import dns.resolver

dns.resolver.default_resolver = dns.resolver.Resolver()
dns.resolver.default_resolver.nameservers = ["8.8.8.8"]

print("lookDNS MADE BY aCoDeR")
print("UNDER MIT LIECENCE")

types = ["A", "AAAA", "MX", "TXT", "CNAME"]
target = input("TARGET WEBSITE: ")

for record in types:
    try:
        result = dns.resolver.resolve(target, record)
        for answer in result:
            print(f"{record}: {answer}")

    except Exception as e:
        print(e)
