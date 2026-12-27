FROM ubuntu:22.04

RUN apt-get update && apt-get install -y \
    tshark \
    binutils \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /challenge
COPY fake_root.pcap .

RUN useradd -m player
USER player

CMD ["bash", "-c", "echo ''; echo '╔══════════════════════════════════════╗'; echo '║   STP FORENSICS CTF — The Fake Root  ║'; echo '╚══════════════════════════════════════╝'; echo ''; echo 'Our network Root Bridge changed without any maintenance!'; echo 'Someone hijacked it. Find the rogue switch MAC address.'; echo ''; echo 'File: /challenge/fake_root.pcap'; echo 'Flag format: CTF{r0gu3_sw1tch_d3t3ct3d_XX:XX:XX:XX:XX:XX}'; echo ''; bash"]
