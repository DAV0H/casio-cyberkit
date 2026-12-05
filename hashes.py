# CRC32 / MD5 / SHA-1 in pure Python (slow but works)
W=0xFFFFFFFF
def rol(x,n):
  return ((x<<n)|(x>>(32-n)))&W
def tob(s):
  return [ord(c)&255 for c in s]
def crc32(b):
  c=W
  for x in b:
    c^=x
    for _ in range(8):
      c=(c>>1)^0xEDB88320 if c&1 else c>>1
  return c^W
K=(0xd76aa478,0xe8c7b756,0x242070db,0xc1bdceee,0xf57c0faf,0x4787c62a,0xa8304613,0xfd469501,
0x698098d8,0x8b44f7af,0xffff5bb1,0x895cd7be,0x6b901122,0xfd987193,0xa679438e,0x49b40821,
0xf61e2562,0xc040b340,0x265e5a51,0xe9b6c7aa,0xd62f105d,0x02441453,0xd8a1e681,0xe7d3fbc8,
0x21e1cde6,0xc33707d6,0xf4d50d87,0x455a14ed,0xa9e3e905,0xfcefa3f8,0x676f02d9,0x8d2a4c8a,
0xfffa3942,0x8771f681,0x6d9d6122,0xfde5380c,0xa4beea44,0x4bdecfa9,0xf6bb4b60,0xbebfbc70,
0x289b7ec6,0xeaa127fa,0xd4ef3085,0x04881d05,0xd9d4d039,0xe6db99e5,0x1fa27cf8,0xc4ac5665,
0xf4292244,0x432aff97,0xab9423a7,0xfc93a039,0x655b59c3,0x8f0ccc92,0xffeff47d,0x85845dd1,
0x6fa87e4f,0xfe2ce6e0,0xa3014314,0x4e0811a1,0xf7537e82,0xbd3af235,0x2ad7d2bb,0xeb86d391)
S=(7,12,17,22,5,9,14,20,4,11,16,23,6,10,15,21)
def pad(b,big):
  n=len(b)*8
  b=b+[0x80]
  while len(b)%64!=56:
    b.append(0)
  L=[(n>>(8*i))&255 for i in range(8)]
  if big:
    L.reverse()
  return b+L
def md5(b):
  b=pad(b,False)
  h=[0x67452301,0xefcdab89,0x98badcfe,0x10325476]
  for o in range(0,len(b),64):
    m=[b[o+4*i]|(b[o+4*i+1]<<8)|(b[o+4*i+2]<<16)|(b[o+4*i+3]<<24) for i in range(16)]
    a,bb,c,d=h
    for i in range(64):
      r=i//16
      if r==0:
        f=(bb&c)|(~bb&d);g=i
      elif r==1:
        f=(d&bb)|(~d&c);g=(5*i+1)%16
      elif r==2:
        f=bb^c^d;g=(3*i+5)%16
      else:
        f=c^(bb|(~d&W));g=(7*i)%16
      f=(f+a+K[i]+m[g])&W
      a=d;d=c;c=bb
      bb=(bb+rol(f,S[r*4+i%4]))&W
    h=[(h[0]+a)&W,(h[1]+bb)&W,(h[2]+c)&W,(h[3]+d)&W]
  o=""
  for v in h:
    for i in range(4):
      o+="%02x"%((v>>(8*i))&255)
  return o
def sha1(b):
  b=pad(b,True)
  h=[0x67452301,0xEFCDAB89,0x98BADCFE,0x10325476,0xC3D2E1F0]
  for o in range(0,len(b),64):
    w=[(b[o+4*i]<<24)|(b[o+4*i+1]<<16)|(b[o+4*i+2]<<8)|b[o+4*i+3] for i in range(16)]
    for i in range(16,80):
      w.append(rol(w[i-3]^w[i-8]^w[i-14]^w[i-16],1))
    a,bb,c,d,e=h
    for i in range(80):
      if i<20:
        f=(bb&c)|(~bb&d);k=0x5A827999
      elif i<40:
        f=bb^c^d;k=0x6ED9EBA1
      elif i<60:
        f=(bb&c)|(bb&d)|(c&d);k=0x8F1BBCDC
      else:
        f=bb^c^d;k=0xCA62C1D6
      t=(rol(a,5)+(f&W)+e+k+w[i])&W
      e=d;d=c;c=rol(bb,30);bb=a;a=t
    h=[(h[0]+a)&W,(h[1]+bb)&W,(h[2]+c)&W,(h[3]+d)&W,(h[4]+e)&W]
  return "".join(["%08x"%v for v in h])
def run():
  print("Hash a text string")
  while True:
    s=input("Text: ")
    if s=="":
      return
    b=tob(s)
    print("CRC32 %08x"%crc32(b))
    print("MD5")
    print(md5(b))
    print("SHA1")
    print(sha1(b))
