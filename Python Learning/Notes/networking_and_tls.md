# Networking & TLS 1.3 Notes

## 1. Local Network (Inside the House)
- **DHCP:** Automatically configures your device when you join Wi-Fi (assigns your private IP, tells you the router's IP, and gives you the DNS server).
- **IP Address (Private vs. Public):** Not a permanent identity—a network location that changes when you switch networks. Private IPs only work inside your local network; your router's public IP faces the internet.
- **MAC Address:** Permanent hardware ID baked into a device's network chip.
- **ARP:** Local-only protocol that maps a local IP address to a MAC address so devices inside the same network can hand data to each other.

## 2. Reaching a Website
- **DNS (UDP Port 53):** Translates a domain name (`youtube.com`) into a public IP address.
- **Ports:** An IP finds the machine (building); a port finds the specific service inside it (door). Typing `https://` automatically targets **port 443**.
- **NAT (Network Address Translation):** Your router swaps your private IP for its own public IP and assigns a temporary source port. When the reply comes back to that temporary port, the router strips the label and sends it back to your private IP.
- **Routing:** How routers pass traffic hop-by-hop across the outside internet.

## 3. Moving Data
- **Packets:** Data chopped into "boxes" with stacked labels—one label for sender/receiver IPs, one for sender/receiver ports, and the actual payload inside.
- **UDP:** Skips the handshake for speed (used for quick lookups like DNS).
- **TCP:** Runs a 3-way handshake to guarantee reliable, ordered delivery. **TCP handles reliability, NOT security.**
- **WebSockets:** Runs over TCP (still using packets and ports), keeping one connection open so either client or server can push real-time updates without constantly re-requesting.

## 4. Server-Side Boundaries & Protection
- **Subnetting:** Splits a network into separate zones (e.g., keeping a database isolated from the public internet).
- **Firewalls / Routing Rules:** The actual "red lights and green lights" controlling what traffic is allowed between zones.
- **Reverse Proxy:** Sits in front of backend servers to handle HTTPS security, route traffic internally, and cache frequent requests.

## 5. TLS 1.3 (Encryption on Top of TCP)
- **Symmetric vs. Asymmetric:**
  - *Asymmetric* = two keys (public + private). Slow, used for identity checks and setup.
  - *Symmetric* = one shared key. Extremely fast, used for actual website traffic.
- **Digital Certificate & CA:** A server's digital ID proving it owns its domain, signed by a trusted Certificate Authority (CA).
- **TLS 1.3 Handshake (1 Round Trip):**
  1. TCP 3-way handshake finishes first.
  2. **Client Hello:** Browser sends TLS 1.3, cipher suites, and its throwaway **Key Share**.
  3. **Server Hello:** Server picks a cipher suite, sends its own **Key Share**, and sends its signed certificate to prove its identity.
  4. **Local Session Key:** Both sides combine the other's Key Share with their own secret number (using modulo math / Diffie-Hellman) to independently compute the exact same **session key**. The session key never travels over the internet.
  5. **Encrypted Traffic:** Both sides switch to fast symmetric encryption using that session key.
- **Forward Secrecy & Zeroization:** Throwaway private keys and session keys only live in RAM and are actively overwritten with `0`s (zeroized) as soon as they're no longer needed—so stealing the server's main private key years later can't unlock old traffic.