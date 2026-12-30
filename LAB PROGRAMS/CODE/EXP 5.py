from datetime import datetime

def generate_report():
    report=[]
    report.append("="*60)
    report.append("DIGITAL FORENSIC INVESTIGATION REPORT")
    report.append("="*60)
    report.append("Investigation Date: "+datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    report.append("Investigation ID: DF-2026-001")
    report.append("\n1. IDENTIFICATION")
    report.append("-"*40)
    report.append("Potential digital evidence sources were identified.")
    report.append("Evidence Sources: Computer, Hard Disk, Log Files")
    report.append("\n2. PRESERVATION")
    report.append("-"*40)
    report.append("Digital evidence integrity must be maintained.")
    report.append("SHA-256 hashing is used to verify evidence integrity.")
    report.append("Original evidence should be protected from modification.")
    report.append("\n3. COLLECTION")
    report.append("-"*40)
    report.append("Relevant digital evidence was collected.")
    report.append("Evidence includes system logs, files and metadata.")
    report.append("Collection details must be documented.")
    report.append("\n4. EXAMINATION AND ANALYSIS")
    report.append("-"*40)
    report.append("Collected evidence was examined for suspicious activity.")
    report.append("File metadata, timestamps and system logs were analysed.")
    report.append("Relevant findings were recorded.")
    report.append("\n5. PRESENTATION")
    report.append("-"*40)
    report.append("Investigation findings were organised into a report.")
    report.append("Evidence details and analysis results were documented.")
    report.append("The report is prepared for review and presentation.")
    report.append("\nINVESTIGATION CONCLUSION")
    report.append("-"*40)
    report.append("The five stages of the digital forensic investigation lifecycle have been documented.")
    report.append("="*60)
    report.append("END OF REPORT")
    report.append("="*60)

    filename="forensic_investigation_report.txt"

    with open(filename,"w") as file:
        file.write("\n".join(report))

    print("\n".join(report))
    print("\nReport generated successfully!")
    print("Saved as:",filename)

generate_report()
