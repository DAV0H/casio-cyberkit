# Security flashcards
import random
AC=(("AAA","AuthN,AuthZ,Accounting"),("ACL","Access Control List"),
("AES","Adv Encryption Std"),("APT","Adv Persistent Threat"),
("BCP","Business Continuity"),("CA","Certificate Authority"),
("CASB","Cloud Access Sec Broker"),("CIA","Confid,Integ,Avail"),
("CRL","Cert Revocation List"),("CSR","Cert Signing Request"),
("CSRF","Cross-Site Req Forgery"),("CVE","Common Vulns+Exposures"),
("DAC","Discretionary Acc Ctrl"),("DLP","Data Loss Prevention"),
("DMZ","Demilitarized Zone"),("DRP","Disaster Recovery Plan"),
("ECC","Elliptic Curve Crypto"),("EDR","Endpoint Detect+Resp"),
("FIM","File Integrity Monitor"),("HIDS","Host Intrusion Detect"),
("HMAC","Hash-based Msg Auth"),("HSM","Hardware Security Mod"),
("IAM","Identity+Access Mgmt"),("IDS","Intrusion Detection"),
("IoC","Indicator of Compromise"),("IPS","Intrusion Prevention"),
("MFA","Multi-Factor Auth"),("MTBF","Mean Time Betw Failure"),
("MTTR","Mean Time To Repair"),("NAC","Network Access Control"),
("OCSP","Online Cert Status"),("OSINT","Open-Source Intel"),
("PAM","Privileged Access Mgmt"),("PFS","Perfect Fwd Secrecy"),
("PII","Personal Ident. Info"),("PKI","Public Key Infra"),
("RBAC","Role-Based Access Ctrl"),("RPO","Recovery Point Obj"),
("RTO","Recovery Time Obj"),("SAML","Sec Assertion Markup"),
("SASE","Secure Access Svc Edge"),("SIEM","Sec Info+Event Mgmt"),
("SLA","Service Level Agreemnt"),("SOAR","Sec Orch,Auto,Response"),
("SSO","Single Sign-On"),("TPM","Trusted Platform Mod"),
("UTM","Unified Threat Mgmt"),("VPN","Virtual Private Net"),
("WAF","Web App Firewall"),("XDR","Extended Detect+Resp"),
("XSS","Cross-Site Scripting"),("ZTNA","Zero Trust Net Access"))
OSI=(("HTTP","7"),("DNS","7"),("SMTP","7"),("FTP","7"),("SSH","7"),
("DHCP","7"),("JPEG","6"),("ASCII","6"),("NetBIOS","5"),("TCP","4"),
("UDP","4"),("IP","3"),("ICMP","3"),("IPsec","3"),("Router","3"),
("OSPF","3"),("Ethernet","2"),("MAC addr","2"),("Switch","2"),
("VLAN","2"),("ARP","2"),("PPP","2"),("Hub","1"),("Fiber/cable","1"),
("Repeater","1"))
AT=(("Fake email steals creds","Phishing"),("Phishing by phone","Vishing"),
("Phishing by SMS","Smishing"),("Phishing execs","Whaling"),
("Infect site victims use","Watering hole"),
("Follow in thru door","Tailgating"),
("1 pwd vs many accounts","Pwd spraying"),
("Reuse leaked user+pwd","Cred stuffing"),
("Script injected in page","XSS"),("SQL in user input","SQL injection"),
("Resend captured auth","Replay"),("Fake ARP replies","ARP poisoning"),
("Fake DNS answers","DNS poisoning"),("Sit between 2 parties","On-path/MITM"),
("Encrypts files, demands $","Ransomware"),
("Runs when condition met","Logic bomb"),("Spreads by itself","Worm"),
("Hides deep in OS/kernel","Rootkit"),("Disguised as legit app","Trojan"),
("Fake AP with same SSID","Evil twin"),("Misspelt domain names","Typosquatting"),
("Force weaker protocol","Downgrade"),("Write past mem buffer","Buffer overflow"),
("Exploit unknown vuln","Zero-day"),("Flood to exhaust svc","DoS/DDoS"))
def order(n):
  ix=list(range(n))
  for i in range(n-1,0,-1):
    j=random.randint(0,i)
    ix[i],ix[j]=ix[j],ix[i]
  return ix
def play(D,auto,cnt):
  ok=0
  done=0
  for i in order(len(D))[:cnt]:
    q,a=D[i]
    g=input(q+"? ").strip()
    if g.lower()=="q":
      break
    done+=1
    if auto:
      if g==a:
        ok+=1
        print("Yes")
      else:
        print("No: layer "+a)
    else:
      print("= "+a)
      if g.lower()==a.lower() or input("Right? y/EXE: ").strip().lower()=="y":
        ok+=1
  print("Score %d/%d"%(ok,done))
def run():
  while True:
    print("1Acronyms 2OSI layer")
    print("3Attacks  (q=stop)")
    c=input("# ").strip()
    if c=="":
      return
    try:
      if c not in ("1","2","3"):
        continue
      n=input("Cards (EXE=10): ").strip()
      n=int(n) if n else 10
      if c=="1":
        play(AC,False,n)
      elif c=="2":
        print("Answer layer 1-7")
        play(OSI,True,n)
      else:
        play(AT,False,n)
    except Exception as e:
      print("Err:",e)
