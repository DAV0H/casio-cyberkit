# Common port lookup + quiz
import random
P=((20,"FTP data"),(21,"FTP"),(22,"SSH/SFTP"),(23,"Telnet"),(25,"SMTP"),(53,"DNS"),
(67,"DHCP srv"),(68,"DHCP cli"),(69,"TFTP"),(80,"HTTP"),(88,"Kerberos"),(110,"POP3"),
(111,"RPCbind"),(123,"NTP"),(135,"MS RPC"),(137,"NetBIOS NS"),(138,"NetBIOS DG"),
(139,"NetBIOS SSN"),(143,"IMAP"),(161,"SNMP"),(162,"SNMP trap"),(389,"LDAP"),
(443,"HTTPS"),(445,"SMB"),(465,"SMTPS"),(514,"Syslog"),(587,"SMTP submit"),
(636,"LDAPS"),(873,"rsync"),(993,"IMAPS"),(995,"POP3S"),(1433,"MSSQL"),
(1521,"Oracle DB"),(1723,"PPTP"),(2049,"NFS"),(3306,"MySQL"),(3389,"RDP"),
(4444,"Metasploit"),(5060,"SIP"),(5432,"PostgreSQL"),(5900,"VNC"),(5985,"WinRM"),
(5986,"WinRM HTTPS"),(6379,"Redis"),(8080,"HTTP alt"),(8443,"HTTPS alt"),
(9200,"Elasticsearch"),(27017,"MongoDB"))
def find(s):
  if s.isdigit():
    n=int(s)
    for p,v in P:
      if p==n:
        print(v)
        return
    print("Not in list")
  else:
    u=s.upper()
    hit=0
    for p,v in P:
      if u in v.upper():
        print("%d %s"%(p,v))
        hit+=1
    if not hit:
      print("Not found")
def quiz():
  ok=0
  for _ in range(10):
    p,v=P[random.randint(0,len(P)-1)]
    a=input(v+" port? ").strip()
    if a==str(p):
      ok+=1
      print("Yes")
    else:
      print("No: "+str(p))
  print("Score %d/10"%ok)
def run():
  print("Port # or name")
  print("q = quiz")
  while True:
    s=input("> ").strip()
    if s=="":
      return
    if s.lower()=="q":
      quiz()
    else:
      find(s)
