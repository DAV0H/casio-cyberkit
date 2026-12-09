# Windows Event ID lookup + quiz
import random
E=((4624,"Logon success"),(4625,"Logon failed"),(4634,"Logoff"),
(4647,"User-initiated logoff"),(4648,"Explicit cred logon"),
(4672,"Admin privs at logon"),(4688,"Process created"),(4689,"Process exited"),
(4697,"Service installed"),(4698,"Sched task created"),(4699,"Sched task deleted"),
(4700,"Sched task enabled"),(4702,"Sched task updated"),
(4719,"Audit policy changed"),(4720,"User acct created"),(4722,"User acct enabled"),
(4723,"Pwd change attempt"),(4724,"Pwd reset attempt"),(4725,"User acct disabled"),
(4726,"User acct deleted"),(4728,"Add to global group"),(4732,"Add to local group"),
(4738,"User acct changed"),(4740,"Account locked out"),(4756,"Add to universal grp"),
(4767,"Account unlocked"),(4768,"Kerberos TGT request"),(4769,"Kerberos svc ticket"),
(4771,"Kerberos preauth fail"),(4776,"NTLM cred validation"),
(4778,"RDP/session reconnect"),(4779,"RDP/session disconnect"),
(4798,"User groups enumerated"),(4799,"Local grp members enum"),
(5140,"Network share access"),(5145,"Share object checked"),
(5156,"WFP conn allowed"),(1102,"Security log cleared"),(104,"System log cleared"),
(7045,"Service installed(Sys)"),(7036,"Service state changed"),
(7040,"Svc start type changed"),(4103,"PowerShell module log"),
(4104,"PowerShell scriptblock"),(1116,"Defender: malware found"),
(1117,"Defender: action taken"),(5001,"Defender: RT prot off"))
L=((2,"Interactive (console)"),(3,"Network (SMB etc)"),(4,"Batch (sched task)"),
(5,"Service"),(7,"Unlock"),(8,"NetworkCleartext"),(9,"NewCredentials(runas)"),
(10,"RemoteInteractive RDP"),(11,"Cached interactive"))
def find(s):
  if s.isdigit():
    n=int(s)
    for i,v in E:
      if i==n:
        print(v)
        return
    print("Not in list")
  else:
    u=s.upper()
    hit=0
    for i,v in E:
      if u in v.upper():
        print("%d %s"%(i,v))
        hit+=1
        if hit%6==0:
          input("[EXE]")
    if not hit:
      print("Not found")
def types():
  for n,v in L:
    print("%2d %s"%(n,v))
    if n==7:
      input("[EXE]")
def quiz():
  ok=0
  for _ in range(10):
    i,v=E[random.randint(0,len(E)-1)]
    a=input(v+"? ").strip()
    if a==str(i):
      ok+=1
      print("Yes")
    else:
      print("No: "+str(i))
  print("Score %d/10"%ok)
def run():
  print("ID or word eg logon")
  print("t=logon types q=quiz")
  while True:
    s=input("> ").strip()
    if s=="":
      return
    l=s.lower()
    if l=="q":
      quiz()
    elif l=="t":
      types()
    else:
      find(s)
