FROM ubuntu:22.04

RUN apt-get update && apt-get install -y \
    sleuthkit \
    binwalk \
    xxd \
    file \
    binutils \
    foremost \
    libimage-exiftool-perl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /challenge

COPY evidence.img.gz .
RUN gunzip evidence.img.gz

RUN useradd -m player
USER player

CMD ["bash", "-c", "echo ''; echo '╔══════════════════════════════════════╗'; echo '║   DISK FORENSICS CTF CHALLENGE       ║'; echo '║   The Deleted Evidence               ║'; echo '╚══════════════════════════════════════╝'; echo ''; echo '[!] A suspects disk image has been recovered.'; echo '[!] Find the hidden flag inside it.'; echo ''; echo 'File location: /challenge/evidence.img'; echo ''; bash"]
