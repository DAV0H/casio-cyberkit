# File signature (magic bytes) lookup
D=(("FFD8FF","JPEG"),("89504E47","PNG"),("47494638","GIF"),("424D","BMP"),
("25504446","PDF"),("504B0304","ZIP/DOCX/XLSX/APK/JAR"),("504B0506","ZIP empty"),
("526172211A07","RAR"),("377ABCAF271C","7-Zip"),("1F8B","GZIP"),("425A68","BZIP2"),
("FD377A585A00","XZ"),("4D5A","Win PE EXE/DLL"),("7F454C46","ELF Linux"),
("CAFEBABE","Java class/MachO fat"),("FEEDFACE","Mach-O 32"),("FEEDFACF","Mach-O 64"),
("CFFAEDFE","Mach-O 64 LE"),("D0CF11E0A1B11AE1","OLE DOC/XLS/MSG"),
("494433","MP3 ID3"),("52494646","RIFF WAV/AVI/WEBP"),("4F676753","OGG"),
("664C6143","FLAC"),("1A45DFA3","MKV/WebM"),("53514C697465","SQLite DB"),
("4C000000","Win LNK"),("72656766","Win Registry hive"),("456C6646696C65","Win EVTX log"),
("4D444D50","Minidump"),("4D534346","CAB"),("7B5C727466","RTF"),("3C3F786D6C","XML"),
("D4C3B2A1","PCAP LE"),("A1B2C3D4","PCAP BE"),("0A0D0D0A","PCAPNG"),
("455646090D0A","EnCase E01"),("4B444D","VMDK"),("636F6E6563746978","VHD"),
("7573746172","TAR (offset 257)"),("2321","Script #!"),("EFBBBF","UTF-8 BOM"),
("FFFE","UTF-16LE BOM"),("FEFF","UTF-16BE BOM"),("000001BA","MPEG PS"),
("66747970","MP4/MOV (offset 4)"))
def look(h):
  h=h.replace(" ","").upper()
  best=None
  for p,n in D:
    if h[:len(p)]==p and (best is None or len(p)>len(best[0])):
      best=(p,n)
  return best
def run():
  print("Enter first hex bytes")
  print("eg 89 50 4E 47")
  while True:
    s=input("> ").strip()
    if s=="":
      return
    r=look(s)
    if r:
      print(r[1])
      print("("+r[0]+")")
    else:
      print("Unknown")
