import hashlib
def calculate_hash(filename):
    sha256=hashlib.sha256()
    with open(filename,"rb") as file:
        for data in iter(lambda:file.read(4096),b""):
            sha256.update(data)
    return sha256.hexdigest()
filename="digital_evidence.txt"
with open(filename,"w") as file:
    file.write("Original digital evidence.")
original_hash=calculate_hash(filename)
print("CHAIN OF CUSTODY VERIFICATION")
print("Original SHA-256:",original_hash)
current_hash=calculate_hash(filename)
if original_hash==current_hash:
    print("Evidence Integrity: VERIFIED")
else:
    print("Evidence Integrity: COMPROMISED")
with open(filename,"a") as file:
    file.write("\nUnauthorized modification.")
modified_hash=calculate_hash(filename)
print("\nModified SHA-256:",modified_hash)
if original_hash==modified_hash:
    print("Evidence Integrity: VERIFIED")
else:
    print("Evidence Integrity: COMPROMISED")
    print("Modification Detected!")
