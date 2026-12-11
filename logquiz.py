# SSH auth log quiz
# Patterns authlog-hunter looks for
from random import randint
O=("A Brute force","B Password spray",
"C Invalid user scan","D Fails then success",
"E Normal login")
# lines, answer, tip
Q=(
(("Fail root 203.0.113.45","Fail root 203.0.113.45","Fail root 203.0.113.45","Fail root 203.0.113.45"),
"A","Many tries, 1 user, 1 IP"),
(("Fail alice 198.51.100.9","Fail bob 198.51.100.9","Fail carol 198.51.100.9","Fail dan 198.51.100.9"),
"B","1 try per user, 1 IP"),
(("Fail invalid admin 45.33.2.1","Fail invalid oracle 45.33.2.1","Fail invalid test 45.33.2.1"),
"C","Usernames that don't exist"),
(("Fail jdoe 198.51.100.7","Fail jdoe 198.51.100.7","Fail jdoe 198.51.100.7","OK pass jdoe 198.51.100.7"),
"D","Success after fails = likely hacked"),
(("OK key jdoe 192.168.1.20",),
"E","Key login from LAN"),
(("Fail ubuntu 185.10.4.2","Fail ubuntu 185.10.4.2","Fail ubuntu 185.10.4.2","Fail ubuntu 185.10.4.2","Fail ubuntu 185.10.4.2"),
"A","Same user hammered"),
(("Fail invalid pi 61.5.8.9","Fail invalid git 61.5.8.9","Fail invalid ftp 61.5.8.9"),
"C","Guessing default accounts"),
(("Fail sam 203.0.113.80","Fail tom 203.0.113.80","Fail amy 203.0.113.80"),
"B","Spray avoids lockouts"),
(("Fail root 91.2.3.4","Fail root 91.2.3.4","OK pass root 91.2.3.4"),
"D","Root login after fails!"),
(("OK key admin 10.0.0.5",),
"E","Normal key login, internal IP"),
)
def run():
  print("Spot the attack!")
  print("EXE alone = quit")
  ok=0
  n=0
  while True:
    q=Q[randint(0,len(Q)-1)]
    print("-- Log:")
    for l in q[0]:
      print(l)
    input("[EXE] choices")
    for o in O:
      print(o)
    a=input("A-E? ").strip().upper()
    if a=="":
      break
    n+=1
    if a==q[1]:
      ok+=1
      print("Yes! "+q[2])
    else:
      print("No: "+q[1]+". "+q[2])
  if n:
    print("Score %d/%d"%(ok,n))
