kaitou=b"\xa5\x5a"
def tocrc(a)
    crc=0xFFFF
    for byte in a:
          crc ^= byte << 8
        for i in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
            else:
                crc = (crc << 1) & 0xFFFF
    return crc
def jieshou(port,timelimit=2）
    buf =bytearray()
    deadline=time.monotomic()+timelimit
    while time.monotonic()<deadline:
            got=port.read(64)
           if got:
               buf+=got
           while True:
                    i=buf.find(kaitou)
                    if i>=0:
                          del buf[:i]
                          len=buf[5]
                          if tocrc( buf[2:6+len)]==buf[6 + len] | (buf[7 + len]<<8)
                               return bytes(buf[:8+len]
                          else
                              del buf[0]
                              continue        
                     else
                          break
            return Flase

def pinzhen(type,seq,data)
    body=bytes([03,type,seq & 0xFF,len(data)])+data
    crc=tocrc(body)
    return kaitou+body+bytes9[c&0xFF,C>>8])

