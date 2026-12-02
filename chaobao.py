import time,struct,serial
kaitou=b"\xa5\x5a"
def tocrc(a):
    crc=0xFFFF
    for byte in a:
          crc ^= byte << 8
        for i in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
            else:
                crc = (crc << 1) & 0xFFFF
    return crc
def jieshou(port,timelimit=2)
    buf =bytearray()
    deadline=time.monotonic()+timelimit
    while time.monotonic()<deadline:
            got=port.read(64)
           if got:
               buf+=got
           while True:
                    i=buf.find(kaitou)
                    if i>=0:
                          del buf[:i]
                        if len(buf)<6:
                            break
                          le=buf[5]
                          if tocrc( buf[2:6+le)]==buf[6 + le] | (buf[7 + le]<<8):
                               return bytes(buf[:8+le]
                          else
                              del buf[0]
                              continue        
                    else
                          break
         return None

def pinzhen(leibie,seq,data)
    body=bytes([0x03,leibie,seq & 0xFF,len(data)])+data
    crc=tocrc(body)
    return kaitou+body+bytes([c&0xFF,C>>8])

