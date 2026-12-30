import re

suspicious_words=["urgent","verify","password","account suspended","click here","free prize","login immediately","bank details","confirm your account"]
suspicious_domains=["tempmail.com","fakebank.com","suspicious-login.com"]

def detect_phishing(sender,subject,body):
    score=0
    reasons=[]
    sender=sender.lower()
    subject=subject.lower()
    body=body.lower()

    if any(domain in sender for domain in suspicious_domains):
        score+=2
        reasons.append("Suspicious sender domain")

    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$",sender):
        score+=2
        reasons.append("Invalid sender email")

    for word in suspicious_words:
        if word in subject:
            score+=1
            reasons.append("Suspicious subject keyword: "+word)

    for word in suspicious_words:
        if word in body:
            score+=1
            reasons.append("Suspicious body keyword: "+word)

    urls=re.findall(r"https?://[^\s]+",body)

    for url in urls:
        if any(domain in url for domain in suspicious_domains):
            score+=2
            reasons.append("Suspicious URL detected")

    print("\nPHISHING EMAIL ANALYSIS")
    print("Sender:",sender)
    print("Subject:",subject)
    print("Risk Score:",score)

    if score>=4:
        print("Classification: HIGH RISK - PHISHING")
    elif score>=2:
        print("Classification: SUSPICIOUS EMAIL")
    else:
        print("Classification: LIKELY SAFE")

    print("\nDetection Reasons:")
    for reason in reasons:
        print("-",reason)

sender=input("Enter sender email: ")
subject=input("Enter email subject: ")
body=input("Enter email body: ")

detect_phishing(sender,subject,body)
