import time,struct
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
def jieshou(port):
    buf =bytearray()
    deadline=time.monotonic()+2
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
                if len(buf)<8+le:
                    break
                if tocrc( buf[2:6+le])==buf[6 + le] | (buf[7 + le]<<8):
                    jieguo= bytes(buf[:8+le])
                    del buf[:8+le]
                    return jieguo
                else:
                    del buf[0]
                    continue        
            else:
                break
    return None

def pinzhen(leibie,seq,data):
    body=bytes([0x03,leibie,seq & 0xFF,len(data)])+data
    crc=tocrc(body)
    return kaitou+body+bytes([crc&0xFF,(crc>>8)&0xFF])
seqnow=0x00
def changeseq():
    global seqnow
    seqnow=(seqnow+1)&0xFF
   
def jizhongchuli(leibie,seqnow,data,port):
   port.write( pinzhen(leibie,seqnow,data))
   return( jieshou(port))
    
   
def dingxiang(port):
    data=struct.pack("<f",float(input("目标角度：")))
    jieguo=jizhongchuli(0x20,seqnow,data,port)
    if jieguo is None:
        print("none")
        return
    shicejiao,mubiaojiao,a=struct.unpack_from("<ffB",jieguo[6:6+jieguo[5]])
    print("收令时青针的实测角：",shicejiao)
    print("已收下的目标角:",mubiaojiao)
    print(a)

def hexiang(port):
    jieguo=jizhongchuli(0x40,seqnow,b'',port)
    if jieguo is None:
        print("none")
        return
    print(jieguo[6],jieguo[7],jieguo[8])
    
    
    
def quyang(port):
    jieguo=jizhongchuli(0x02,seqnow,b'',port)
    if jieguo is None:
        print("none")
        return
    banben,shicejiao,mubiaojiao,yi,er,san,a,kedu=struct.unpack_from("<HffHHHBB",jieguo[6:6+jieguo[5]])
    print("样本号",banben)
    print("青针实测角",shicejiao)
    print("目标角",mubiaojiao)
    print(yi,er,san)
    print(a,kedu)  

def dipian(port):
    yangbenhao=int(input("样本号"))
    tongdao=int(input("通道号"))
    shicejiao=float(input("实测角"))
    liangdu=int(input("亮度"))
    data=struct.pack("<BHGFH",1,yangbenhao,tongdao,shicejiao,liangdu)
    jieguo=jizhongchuli(0x30,seqnow,data,port)
    
    
def dizhang(port):
    jieguo=jizhongchuli(0x03,seqnow,b'',port)
    if jieguo is None:
        print("none")
        return

    gq1,gq2,gq3,max1,max2,max3,kedu,zhuangtai=struct.unpack_from("<HHHHHHBB",jieguo[6:6+jieguo[5]])
    print(gq1,gq2,gq3,max1,max2,max3,kedu,zhuangtai)
    
    
   
def main():
    import serial
    t=input("路径：")
    port=serial.Serial(t,115200,timeout=0.1)
    while True:
        order=input()
    
        if order=="20":
            dingxiang(port)
        if order=="02":
            quyang(port)
        if order=="30":
            dipian(port)
        if order=="03":
            dizhang(port)
        if order=="40":
            hexiang(port)
        changeseq()
        continue
main()

    
    

