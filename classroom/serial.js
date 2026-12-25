'use strict';
class SerialBrick {
  static async open(port) {
    await port.open({baudRate:115200,bufferSize:4096});
    try {return new SerialBrick(port);}
    catch (error) {await port.close(); throw error;}
  }
  constructor(port) {
    this.port=port;
    this.reader=port.readable.getReader();
    this.writer=port.writable.getWriter();
  }
  async exchange(command) {
    if (this.closed || this.busy || command.length>1024 || command.length<6 ||
        command[0]+256*command[1]+2!==command.length || command[4]>1) throw Error('packet');
    this.busy=true;
    let timer;
    try {
      const timeout=new Promise((_,reject)=>{timer=setTimeout(()=>reject(Error('timeout')),8000);});
      return await Promise.race([timeout,this.roundTrip(command)]);
    } catch (error) {
      this.close();
      throw error;
    } finally {clearTimeout(timer); this.busy=false;}
  }
  async roundTrip(command) {
    await this.writer.write(command);
    const buffer=new Uint8Array(1024);
    let used=0, expected=0;
    while (!expected || used<expected) {
      const {value,done}=await this.reader.read();
      if (done || !value?.length || used+value.length>buffer.length) throw Error('incomplete');
      buffer.set(value,used);
      used+=value.length;
      if (used>=2) {
        expected=2+buffer[0]+256*buffer[1];
        if (expected<5 || expected>buffer.length || used>expected) throw Error('size');
      }
    }
    // studio.mobile checks the counter, command, status and exact result size.
    return buffer.slice(0,used);
  }
  async close() {
    if (this.closed) return;
    this.closed=true;
    await Promise.allSettled([this.reader.cancel(),this.writer.abort()]);
    this.reader.releaseLock();
    this.writer.releaseLock();
    try {await this.port.close();} catch {}
  }
}
