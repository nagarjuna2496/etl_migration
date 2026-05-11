import hashlib

def row_count_validation(a,b): return a==b
def checksum_validation(rows):
 h=hashlib.md5()
 for r in rows: h.update(str(r).encode())
 return h.hexdigest()
