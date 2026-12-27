# The Witcher’s Sign — Complete Development Log

**Author:** tomcatfisher  
**Event:** BluRange CTF  
**Final category:** Misc  
**Development recorded:** October 20–22, 2026  
**Document type:** Private organizer development history and reconstruction guide

> **Contains the real flag, implementation, and organizer procedures. Do not upload this file as a challenge attachment.**

## Scope and how to use this document

This log reconstructs the development process from the commands, source listings, outputs, and decisions visible in the shared conversation. It includes abandoned approaches, errors, the complete initial source files, the patches that produced the final version, validation commands, packaging, and later solve/writeup work.

It is not an exported shell history. Commands suggested but not confirmed are labeled. Identical repeats are recorded as repeats rather than duplicated throughout the document; no unique development command has intentionally been omitted. Full package-manager progress output is summarized, while errors and important results are retained.

**Do not paste the entire document as one script.** Early sections contain failed or superseded commands. Follow the chronology when reconstructing the original build, or use the final-state summary to understand which decisions were retained. Replace example paths only where explicitly indicated. Runtime secrets were randomly generated on the builder; their bytes were never posted in this chat, so they cannot be reconstructed from this log alone. Preserve the original `private/salt.bin`, `private/unlock.bin`, and media-ID file to reproduce the same encrypted constants.

### Status labels

- **Confirmed:** execution or result was supplied in the chat.
- **Proposed:** a command was given, but no execution output was supplied.
- **Superseded:** the approach was replaced by a later decision.
- **Expected:** an anticipated test result, not a claim that the test was observed.

## Contents

1. Final design and directory layout
2. Initial planning and Windows/WSL attempts
3. Kali host setup and ISO inspection
4. Extracting the ISO and live filesystem
5. Missing Ghidra, chroot setup, and repository troubleshooting
6. Switching the planted file to radare2
7. Media identifier and initial flag generator
8. Eight-instruction VM and C VM verification
9. Initial main program and chroot checks
10. Closing the no-key shortcut
11. Retaining the unlock IV and testing the full recovery chain
12. Installing the binary, launcher, and manual
13. Cleanup and SquashFS rebuild
14. Checksum generation and hybrid ISO rebuild
15. Live validation, BIOS decision, and debugger test
16. Public description, upload files, and difficulty decisions
17. Player-perspective analysis and solver commands
18. Final state, known limitations, and release checklist

## 1. Final design and directory layout

| Item | Final value |
| --- | --- |
| Challenge | The Witcher’s Sign |
| Category | Misc; originally discussed as Reverse Engineering |
| Author | tomcatfisher; early planning used Viper |
| Tool | `hexenwerk` |
| Real flag | `BluRange{ziREaeL_cUts_t0mc@t}` |
| Decoy | `BluRange{silver_is_not_the_answer}` |
| Input ISO | `kali-linux-2026.2-live-amd64.iso` |
| Builder project | `/home/tomcat/Drive/witchers-sign` |
| Final ISO | `output/witchers-sign.iso` |
| Checksum | `output/witchers-sign.iso.sha256` |
| Planted file | `/usr/share/doc/radare2/analysis-notes.txt` |
| Media ID file | `/.disk/hexenwerk-id` on the ISO |
| Runtime media path | `/run/live/medium/.disk/hexenwerk-id` |
| Supported boot mode | Legacy BIOS; UEFI entries retained but not runtime-tested |
| Hidden invocation | `hexenwerk --attune HEX_KEY` |
| Unlock key | 16 bytes, supplied as 32 hexadecimal characters |

The ISO is the delivery container and intended execution environment. An offline solution remains valid because all cryptographic inputs are distributed with it.

Directory roles:

| Directory | Contents | Distribute? |
| --- | --- | --- |
| `original/` | Untouched original Kali ISO | No |
| `src/` | C sources, generator, constants, launcher, manual | No |
| `private/` | Flag, random salt, random unlock key, source backups | No |
| `build/rootfs/` | Expanded and modified Kali filesystem | No |
| `build/iso/` | ISO staging tree | No |
| `build/` | Test binaries, unstripped executable, temporary outputs | No |
| `output/` | Final challenge ISO and SHA-256 checksum | Yes, the two final files only |

## 2. Initial planning and Windows/WSL attempts

The initial design proposed remastering an existing Kali live ISO: extract ISO → unsquash filesystem → modify in a chroot → resquash → refresh checksums → rebuild with preserved hybrid boot.

Early ideas included a Ghidra `tips.txt` plant, an ISO UUID as a key input, a custom VM, split flag reconstruction, and debugger decoys. A proposed anti-AI text header was never implemented. The final VM instruction set and media-ID source differ from that preliminary plan.

### 2.1 Windows diagnostic — confirmed

PowerShell:

```powershell
wsl --list --verbose
```

The command printed WSL installation/help text instead of installed distributions. This suggested that WSL setup was incomplete; it did not establish that a usable Linux distribution was installed.

### 2.2 Proposed Ubuntu installation — not confirmed

```powershell
wsl --install -d Ubuntu
```

Instructions were to run Administrator PowerShell, restart if prompted, launch Ubuntu, create a user, then repeat:

```powershell
wsl --list --verbose
```

The user asked to avoid Ubuntu. Kali WSL was suggested instead:

```powershell
wsl --install -d kali-linux
```

**Superseded:** the user already had Kali installed on another device and switched to that device. No successful WSL installation was reported. No ISO modifications were made on Windows.

## 3. Kali host setup and ISO inspection

### 3.1 Initial setup commands — proposed

These were originally given with a home-directory project path:

```bash
sudo apt update
sudo apt install -y xorriso squashfs-tools build-essential libssl-dev python3 rsync
mkdir -p ~/witchers-sign/{original,src,private,build,output}
printf '%s' 'BluRange{ziREaeL_cUts_t0mc@t}' > ~/witchers-sign/private/flag.txt
chmod 600 ~/witchers-sign/private/flag.txt
cp "/path/to/your/kali-live.iso" ~/witchers-sign/original/kali-live.iso
df -h ~/witchers-sign
xorriso -indev ~/witchers-sign/original/kali-live.iso -ls /live
xorriso -indev ~/witchers-sign/original/kali-live.iso -report_el_torito plain
```

`/path/to/your/kali-live.iso` was an example placeholder. The actual project was created under `~/Drive/witchers-sign` and retained the original ISO filename.

### 3.2 Actual inspection — confirmed

From `~/Drive`:

```bash
df -h ./witchers*
xorriso -indev ./witchers-sign/original/kali-linux-2026.2-live-amd64.iso
xorriso -indev ./witchers-sign/original/kali-linux-2026.2-live-amd64.iso -report_el_torito plain
```

Observed disk space: `/home` had approximately **130 GB available**. xorriso version was **1.5.6**. The original volume ID was `Kali Live`.

The original image reported:

| Boot item | Value |
| --- | --- |
| Boot record | El Torito, MBR isohybrid |
| Catalog | `/isolinux/boot.cat` |
| BIOS image | `/isolinux/isolinux.bin` |
| BIOS image options | boot-info-table, isohybrid-suitable |
| UEFI image | `/boot/grub/efi.img` |

The message that boot information was “currently set to be discarded” described xorriso’s default pending write behavior. These inspection commands did not modify the source ISO.

## 4. Extracting the ISO and live filesystem — confirmed

```bash
cd ~/Drive/witchers-sign
mkdir -p src private build output

xorriso -osirrox on   -indev original/kali-linux-2026.2-live-amd64.iso   -extract / build/iso

ls -lh build/iso/live/
sudo unsquashfs -d build/rootfs build/iso/live/filesystem.squashfs
cat build/rootfs/etc/os-release

sudo find build/rootfs/usr/share build/rootfs/opt   -maxdepth 8 -iname '*ghidra*' -print

sudo ls -l build/rootfs/usr/share/ghidra/Ghidra/Features/Base/data/tips.txt
```

Observed `/live` contents included:

- `filesystem.squashfs` — approximately 4.3 GB.
- `filesystem.packages`.
- `initrd.img` and `initrd.img-6.19.14+kali-amd64`.
- `vmlinuz` and `vmlinuz-6.19.14+kali-amd64`.
- `memtest`.

Extraction created 335,403 files, 36,861 directories, 47,398 symlinks, 9 device nodes, and 13 hardlinks. `/etc/os-release` identified Kali Rolling **2026.2**, `IMAGE_ID=live`, and `BUILD_ID=20260622T151400Z`.

Ghidra menu entries and icons existed, but the intended Ghidra data path did not:

```text
ls: cannot access 'build/rootfs/usr/share/ghidra/Ghidra/Features/Base/data/tips.txt': No such file or directory
```

## 5. Missing Ghidra, chroot setup, and repository troubleshooting

### 5.1 Confirm what was installed — confirmed

The user posted the same results twice; the commands are shown once here.

```bash
grep -i ghidra build/iso/live/filesystem.packages
sudo find build/rootfs/usr/lib -maxdepth 8 -iname '*ghidra*' -print
cat build/rootfs/usr/share/kali-menu/applications/kali-ghidra.desktop

sudo chroot build/rootfs /bin/sh -c '
for tool in gcc make python3; do
    command -v "$tool" || true
done
test ! -f /usr/include/openssl/sha.h || echo "OpenSSL headers available"
' 
```

The package search and `/usr/lib` search returned no Ghidra installation. The launcher invoked `ghidra`, but a launcher alone did not prove the package existed. `gcc`, `make`, and `python3` existed inside the extracted system. OpenSSL development headers were missing.

### 5.2 Prepare chroot mounts and DNS — confirmed

```bash
cd ~/Drive/witchers-sign
sudo mount --rbind /dev build/rootfs/dev
sudo mount --make-rslave build/rootfs/dev
sudo mount -t proc proc build/rootfs/proc
sudo mount --rbind /sys build/rootfs/sys
sudo mount --make-rslave build/rootfs/sys

sudo mv build/rootfs/etc/resolv.conf build/rootfs/etc/resolv.conf.hexenwerk-backup
sudo cp -L /etc/resolv.conf build/rootfs/etc/resolv.conf
sudo chroot build/rootfs apt-get update
```

The `--make-rslave` commands isolate propagation for the bind-mounted trees. The original resolver configuration was preserved for restoration before packaging.

The update contacted the online repository successfully, but failed on a live-media repository unavailable inside the chroot:

```text
E: Failed to fetch file:/run/live/medium/dists/kali-last-snapshot/main/binary-amd64/Packages
File not found - ... (2: No such file or directory)
E: Some index files failed to download. They have been ignored, or old ones used instead.
```

The initial follow-on commands below were proposed before that problem was reported; they were superseded by the temporary-source method:

```bash
sudo chroot build/rootfs apt-get install ghidra libssl-dev
sudo chroot build/rootfs dpkg -L ghidra | grep -E '/Ghidra/Features/Base/data$|/tips[^/]*$|/bin/ghidra$'
sudo chroot build/rootfs test -f /usr/include/openssl/sha.h   && echo "OpenSSL headers ready"

# Initially proposed restoration; actual restoration happened during cleanup.
sudo rm build/rootfs/etc/resolv.conf
sudo mv build/rootfs/etc/resolv.conf.hexenwerk-backup build/rootfs/etc/resolv.conf
```

### 5.3 Use a temporary online-only package source

This avoids the unavailable `file:/run/live/medium` repository without permanently replacing the ISO’s APT configuration.

```bash
cd ~/Drive/witchers-sign
printf '%s\n'   'deb http://kali.download/kali kali-rolling main contrib non-free non-free-firmware'   | sudo tee build/rootfs/tmp/hexenwerk-build.list

sudo chroot build/rootfs apt-get   -o Dir::Etc::sourcelist=/tmp/hexenwerk-build.list   -o Dir::Etc::sourceparts=-   update

sudo chroot build/rootfs apt-get   -o Dir::Etc::sourcelist=/tmp/hexenwerk-build.list   -o Dir::Etc::sourceparts=-   install ghidra libssl-dev

sudo chroot build/rootfs dpkg -L ghidra   | grep -E '/Ghidra/Features/Base/data$|/tips[^/]*$|/bin/ghidra$'

sudo chroot build/rootfs test -f /usr/include/openssl/sha.h   && echo "OpenSSL headers ready"
```

The user reported that Ghidra downloaded too slowly. A temporary mirror switch was proposed. Interruption was advised only during download, not while packages were unpacking or being configured.

### 5.4 Slow-download mirror attempt — superseded

```bash
cd ~/Drive/witchers-sign
printf '%s\n'   'deb http://http.kali.org/kali kali-rolling main contrib non-free non-free-firmware'   | sudo tee build/rootfs/tmp/hexenwerk-build.list

sudo chroot build/rootfs apt-get   -o Dir::Etc::sourcelist=/tmp/hexenwerk-build.list   -o Dir::Etc::sourceparts=-   install ghidra libssl-dev
```

The user reported “not found” and switched back. The exact failing URL was not supplied. The suggestion had also omitted refreshing indexes after switching; the corrected sequence was:

```bash
cd ~/Drive/witchers-sign
printf '%s\n'   'deb http://kali.download/kali kali-rolling main contrib non-free non-free-firmware'   | sudo tee build/rootfs/tmp/hexenwerk-build.list

sudo chroot build/rootfs apt-get   -o Dir::Etc::sourcelist=/tmp/hexenwerk-build.list   -o Dir::Etc::sourceparts=-   update

sudo chroot build/rootfs apt-get   -o Dir::Etc::sourcelist=/tmp/hexenwerk-build.list   -o Dir::Etc::sourceparts=-   install ghidra libssl-dev
```

**Decision:** abandon the Ghidra download and plant the reference file inside a tool already present. No successful Ghidra installation was reported.

## 6. Switching the planted file to radare2

### 6.1 Check installed alternatives — confirmed

```bash
cd ~/Drive/witchers-sign

grep -Ei '^(radare2|rizin|binwalk|exiftool|libimage-exiftool-perl|aircrack-ng|gdb)[[:space:]]'   build/iso/live/filesystem.packages

find build/rootfs/usr/share/doc -maxdepth 1 -type d   \( -iname '*radare*' -o -iname '*rizin*' -o -iname '*binwalk*'   -o -iname '*exiftool*' -o -iname '*aircrack*' -o -name 'gdb' \)
```

The package list included `aircrack-ng`, `binwalk`, `libimage-exiftool-perl`, and **radare2 6.0.4+dfsg-1**. The `radare2` documentation directory existed. The final planted path became `/usr/share/doc/radare2/analysis-notes.txt`.

### 6.2 Create and install the planted file — confirmed

```bash
cd ~/Drive/witchers-sign
mkdir -p src private
```

```bash
cat > src/analysis-notes.txt <<'EOF'
Binary analysis reference notes

Confirm architecture and byte order before interpreting instruction bytes.
Preserve original offsets when comparing extracted sections.
Review cross-references before assigning names to unknown functions.
Treat printable strings as observations until code references confirm their use.
For small interpreters, record opcode widths and stack effects separately.
Compare arithmetic results using the operand width of the target machine.

Reference profile: 7c29-a641-03de-b852
EOF
```

```bash
sudo install -m 0644 src/analysis-notes.txt   build/rootfs/usr/share/doc/radare2/analysis-notes.txt

if [ ! -e private/flag.txt ]; then
    printf '%s' 'BluRange{ziREaeL_cUts_t0mc@t}' > private/flag.txt
fi
chmod 600 private/flag.txt

sha256sum src/analysis-notes.txt   build/rootfs/usr/share/doc/radare2/analysis-notes.txt

sudo chroot build/rootfs /bin/sh -c '
if test -f /usr/include/openssl/sha.h; then
    echo "OpenSSL headers available"
else
    echo "OpenSSL headers missing"
fi
' 
```

The user repeated the conditional flag-file creation once; because the file already existed, the second invocation did not overwrite it. The header check still reported missing OpenSSL headers.

### 6.3 Install only the development package — confirmed

```bash
sudo chroot build/rootfs apt-get   -o Dir::Etc::sourcelist=/tmp/hexenwerk-build.list   -o Dir::Etc::sourceparts=-   install --no-install-recommends libssl-dev

sudo chroot build/rootfs test -f /usr/include/openssl/sha.h   && echo "OpenSSL headers ready"

sha256sum src/analysis-notes.txt   build/rootfs/usr/share/doc/radare2/analysis-notes.txt
```

APT installed `libssl-dev` and upgraded `libssl3t64`, `openssl`, and `openssl-provider-legacy` to 3.6.4-1. No packages were removed. The remaining download was approximately 4.7 MB and completed successfully.

Both reference-file copies had this hash:

```text
88480d9df93407093dfc7e5f8ec033be0703e8433b6432cbc257e265f8a3426d
```

## 7. Media identifier and initial flag generator

### 7.1 Replace the ambiguous ISO-UUID plan

The early discussion confused a volume label and `.disk/info` with an ISO UUID. The implemented design instead uses a fixed challenge-specific media ID file. It is readable offline and stable across ISO rebuilds.

### 7.2 Create the media ID once — confirmed

```bash
cd ~/Drive/witchers-sign
mkdir -p build/iso/.disk
chmod u+w build/iso/.disk

python3 - <<'PY'
from pathlib import Path
import uuid

p = Path("build/iso/.disk/hexenwerk-id")
if not p.exists():
    p.write_bytes(uuid.uuid4().hex.encode("ascii"))
print("Challenge media ID:", p.read_text())
PY
```

Observed ID:

```text
2688c6c4863a405f9b3b37b41b92af4e
```

It is stored as exactly 32 ASCII bytes, with no trailing newline. It is not hex-decoded before hashing.

### 7.3 Initial `flag_gen.py` — confirmed

This first version did not yet require an unlock token. Section 10 patches it to the final design.

```bash
cat > src/flag_gen.py <<'PY'
#!/usr/bin/env python3
"""Organizer-only generator. Never include this script or flag.txt in the ISO."""

import hashlib
import secrets
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

def sha(data):
    return hashlib.sha256(data).digest()

def encrypt(plain, key, iv):
    # Chained byte transform; the VM will implement the inverse.
    previous = iv[0]
    result = bytearray()
    for i, value in enumerate(plain):
        mask = key[i % 32] ^ iv[i % 16]
        encoded = ((value ^ mask) + previous) & 0xff
        result.append(encoded)
        previous = encoded
    return bytes(result)

def decrypt(cipher, key, iv):
    previous = iv[0]
    result = bytearray()
    for i, value in enumerate(cipher):
        mask = key[i % 32] ^ iv[i % 16]
        result.append(((value - previous) & 0xff) ^ mask)
        previous = value
    return bytes(result)

def c_array(name, data):
    values = ", ".join(f"0x{x:02x}" for x in data)
    return f"static const unsigned char {name}[{len(data)}] = {{{values}}};"

def main():
    flag = (BASE / "private/flag.txt").read_bytes()
    planted = (BASE / "src/analysis-notes.txt").read_bytes()
    installed = (
        BASE / "build/rootfs/usr/share/doc/radare2/analysis-notes.txt"
    ).read_bytes()
    media = (BASE / "build/iso/.disk/hexenwerk-id").read_bytes()

    if planted != installed:
        raise SystemExit("ERROR: planted file differs from source")
    if not flag.startswith(b"BluRange{") or not flag.endswith(b"}"):
        raise SystemExit("ERROR: flag format or trailing newline")
    if len(media) != 32:
        raise SystemExit("ERROR: media ID must contain exactly 32 bytes")

    # Preserve the salt across runs so builds can be reproduced.
    salt_path = BASE / "private/salt.bin"
    if not salt_path.exists():
        salt_path.write_bytes(secrets.token_bytes(32))
        salt_path.chmod(0o600)
    salt = salt_path.read_bytes()
    if len(salt) != 32:
        raise SystemExit("ERROR: invalid salt length")

    master = sha(media + planted + salt)
    key_a = sha(master + b"\x01")
    key_b = sha(master + b"\x02")

    # Distinct, deterministic IVs for the two flag halves.
    iv_a = sha(salt + b"iv-A")[:16]
    iv_b = sha(salt + b"iv-B")[:16]

    split = len(flag) // 2
    blob_a = encrypt(flag[:split], key_a, iv_a)
    blob_b = encrypt(flag[split:], key_b, iv_b)

    recovered = decrypt(blob_a, key_a, iv_a)
    recovered += decrypt(blob_b, key_b, iv_b)
    if recovered != flag:
        raise SystemExit("ERROR: encryption round-trip failed")

    decoy = b"BluRange{silver_is_not_the_answer}"
    arrays = {
        "HW_SALT": salt,
        "HW_IV_A": iv_a,
        "HW_IV_B": iv_b,
        "HW_BLOB_A": blob_a,
        "HW_BLOB_B": blob_b,
        "HW_MEDIA_HASH": sha(media),
        "HW_PLANTED_HASH": sha(planted),
        "HW_DECOY_ENC": bytes(x ^ 0xde for x in decoy),
    }

    header = [
        "#ifndef HEXENWERK_CONSTANTS_H",
        "#define HEXENWERK_CONSTANTS_H",
    ]
    header.extend(c_array(name, data) for name, data in arrays.items())
    header.append("#endif")
    output = BASE / "src/constants.h"
    output.write_text("\n".join(header) + "\n", encoding="ascii")

    print("Created src/constants.h")
    print(f"Encrypted halves: {len(blob_a)} + {len(blob_b)} bytes")
    print("Planted-file match: PASS")
    print("Encryption round-trip: PASS")

if __name__ == "__main__":
    main()
PY
```

```bash
python3 src/flag_gen.py
```

Observed output:

```text
Created src/constants.h
Encrypted halves: 14 + 15 bytes
Planted-file match: PASS
Encryption round-trip: PASS
```

An earlier expected-output example incorrectly said 13 + 14. The actual flag is **29 bytes**, so **14 + 15 is correct**.

## 8. Eight-instruction VM and C VM verification

The preliminary instruction proposal was changed to `LOAD, STORE, XOR, SUB, MOV, ADD, JLT, HALT`, allowing direct buffer access and chained subtraction.

### 8.1 Complete `vm.h` — confirmed

```bash
cat > src/vm.h <<'EOF'
#ifndef HEXENWERK_VM_H
#define HEXENWERK_VM_H

#include <stddef.h>
#include <stdint.h>

/* Each instruction occupies four bytes: opcode, a, b, c. */
enum {
    HW_LOAD  = 0x31,
    HW_STORE = 0x72,
    HW_XOR   = 0x19,
    HW_SUB   = 0xa4,
    HW_MOV   = 0x58,
    HW_ADD   = 0xc3,
    HW_JLT   = 0x86,
    HW_HALT  = 0xef
};

/*
 * Registers:
 * r0 = index, r1 = working byte, r2 = saved ciphertext
 * r3 = key/IV byte, r6 = previous ciphertext, r7 = length
 *
 * Input banks: 0 = ciphertext, 1 = key, 2 = IV.
 * LOAD wraps its index within the selected bank.
 */
static int hw_vm_run(
    const uint8_t *code, size_t code_len,
    const uint8_t *cipher, size_t length,
    const uint8_t key[32], const uint8_t iv[16],
    uint8_t *output, size_t capacity)
{
    if (!code || !cipher || !key || !iv || !output)
        return -1;
    if (!code_len || code_len % 4 || !length ||
        length > 4096 || capacity < length)
        return -1;

    const uint8_t *banks[3] = {cipher, key, iv};
    const size_t sizes[3] = {length, 32, 16};
    uint32_t r[8] = {0};
    size_t pc = 0;
    size_t written = 0;
    size_t budget = length * 32 + 64;
    const size_t instructions = code_len / 4;

    r[6] = iv[0];
    r[7] = (uint32_t)length;

    while (budget--) {
        if (pc >= instructions)
            return -1;

        const uint8_t *ins = code + pc * 4;
        uint8_t op = ins[0], a = ins[1], b = ins[2], c = ins[3];
        ++pc;

        switch (op) {
        case HW_LOAD:
            if (a >= 8 || b >= 3 || c >= 8)
                return -1;
            r[a] = banks[b][r[c] % sizes[b]];
            break;

        case HW_STORE:
            if (a >= 8 || b >= 8 || r[b] >= length)
                return -1;
            /* Require sequential writes with no skipped bytes. */
            if (r[b] != written)
                return -1;
            output[written++] = (uint8_t)r[a];
            break;

        case HW_XOR:
            if (a >= 8 || b >= 8)
                return -1;
            r[a] ^= r[b];
            break;

        case HW_SUB:
            if (a >= 8 || b >= 8)
                return -1;
            r[a] = (r[a] - r[b]) & 0xffu;
            break;

        case HW_MOV:
            if (a >= 8 || b >= 8)
                return -1;
            r[a] = r[b];
            break;

        case HW_ADD:
            if (a >= 8 || b >= 8)
                return -1;
            r[a] = r[b] + c;
            break;

        case HW_JLT:
            if (a >= 8 || b >= 8 || c >= instructions)
                return -1;
            if (r[a] < r[b])
                pc = c;
            break;

        case HW_HALT:
            return written == length ? 0 : -1;

        default:
            return -1;
        }
    }

    return -1; /* Invalid program or execution budget exhausted. */
}

/* Decryption is expressed by this program, interpreted above. */
static const uint8_t HW_PROGRAM[] = {
    HW_LOAD,  1, 0, 0,   /* r1 = ciphertext[index] */
    HW_MOV,   2, 1, 0,   /* save ciphertext for chaining */
    HW_SUB,   1, 6, 0,   /* subtract previous ciphertext */
    HW_LOAD,  3, 1, 0,   /* r3 = key[index % 32] */
    HW_XOR,   1, 3, 0,
    HW_LOAD,  3, 2, 0,   /* r3 = IV[index % 16] */
    HW_XOR,   1, 3, 0,
    HW_STORE, 1, 0, 0,   /* output[index] = r1 */
    HW_MOV,   6, 2, 0,   /* update chaining byte */
    HW_ADD,   0, 0, 1,   /* index += 1 */
    HW_JLT,   0, 7, 0,   /* repeat while index < length */
    HW_HALT,  0, 0, 0
};

static int hw_vm_decrypt(
    const uint8_t *cipher, size_t length,
    const uint8_t key[32], const uint8_t iv[16],
    uint8_t *output, size_t capacity)
{
    return hw_vm_run(
        HW_PROGRAM, sizeof(HW_PROGRAM),
        cipher, length, key, iv, output, capacity);
}

#endif
EOF
```

```bash
gcc -std=c11 -Wall -Wextra -Werror   -x c -fsyntax-only - <<'EOF'
#include "src/vm.h"

int main(void)
{
    uint8_t cipher[1] = {0};
    uint8_t key[32] = {0};
    uint8_t iv[16] = {0};
    uint8_t output[1];

    return hw_vm_decrypt(cipher, 1, key, iv, output, sizeof(output));
}
EOF
```

The command produced no output, indicating that the syntax/warning check passed. It did not execute the VM.

### 8.2 Execute the actual C VM — confirmed

This test compiles a shared wrapper, reads the generated header arrays, derives the original keys, and compares VM output to the private flag. It also checks rejection of an undersized output buffer. Run this version only before the unlock-token patch in section 10.

```bash
python3 - <<'PY'
import ctypes
import hashlib
from pathlib import Path
import re
import subprocess

base = Path.cwd()

# Compile a temporary wrapper around the actual C interpreter.
wrapper = r'''
#include "vm.h"

int vm_check(const unsigned char *cipher, size_t length,
             const unsigned char *key, const unsigned char *iv,
             unsigned char *output, size_t capacity)
{
    return hw_vm_decrypt(cipher, length, key, iv, output, capacity);
}
'''

subprocess.run(
    [
        "gcc", "-std=c11", "-Wall", "-Wextra", "-Werror",
        "-shared", "-fPIC", "-O2", "-I", str(base / "src"),
        "-x", "c", "-", "-o", str(base / "build/vm-check.so"),
    ],
    input=wrapper,
    text=True,
    check=True,
)

# Read the exact byte arrays emitted by flag_gen.py.
header = (base / "src/constants.h").read_text()

def constant(name):
    match = re.search(
        rf"\b{re.escape(name)}\[\d+\]\s*=\s*\{{([^}}]*)\}}",
        header,
    )
    if not match:
        raise RuntimeError(f"Missing constant: {name}")
    return bytes(int(x, 16) for x in re.findall(r"0x[0-9a-fA-F]+", match[1]))

def sha(data):
    return hashlib.sha256(data).digest()

media = (base / "build/iso/.disk/hexenwerk-id").read_bytes()
planted = (
    base / "build/rootfs/usr/share/doc/radare2/analysis-notes.txt"
).read_bytes()

assert sha(media) == constant("HW_MEDIA_HASH"), "Media ID mismatch"
assert sha(planted) == constant("HW_PLANTED_HASH"), "Planted file mismatch"

master = sha(media + planted + constant("HW_SALT"))

library = ctypes.CDLL(str(base / "build/vm-check.so"))
run = library.vm_check
byte_pointer = ctypes.POINTER(ctypes.c_ubyte)
run.argtypes = [
    byte_pointer, ctypes.c_size_t,
    byte_pointer, byte_pointer,
    byte_pointer, ctypes.c_size_t,
]
run.restype = ctypes.c_int

def buffer(data):
    return (ctypes.c_ubyte * len(data)).from_buffer_copy(data)

recovered = bytearray()

for label, tag in (("A", b"\x01"), ("B", b"\x02")):
    cipher = constant("HW_BLOB_" + label)
    key = sha(master + tag)
    iv = constant("HW_IV_" + label)
    output = (ctypes.c_ubyte * len(cipher))()

    result = run(
        buffer(cipher), len(cipher), buffer(key),
        buffer(iv), output, len(output),
    )
    assert result == 0, f"VM failed on half {label}"
    recovered.extend(bytes(output))

    result = run(
        buffer(cipher), len(cipher), buffer(key),
        buffer(iv), output, len(output) - 1,
    )
    assert result == -1, "VM accepted an undersized output buffer"
    print(f"Half {label}: C VM execution PASS")

expected = (base / "private/flag.txt").read_bytes()
assert bytes(recovered) == expected, "C VM output differs from flag.txt"

print("Full flag comparison: PASS")
print("Output bounds check: PASS")
print("Recovered length:", len(recovered))
PY
```

Observed output:

```text
Half A: C VM execution PASS
Half B: C VM execution PASS
Full flag comparison: PASS
Output bounds check: PASS
Recovered length: 29
```

## 9. Initial main program and chroot checks

### 9.1 Complete initial `hexenwerk.c` — confirmed

This is the version before the unlock-key requirement. Apply section 10’s patch afterward to obtain the final behavior.

```bash
cat > src/hexenwerk.c <<'EOF'
#define _GNU_SOURCE
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>
#include <unistd.h>
#include <sys/ptrace.h>
#include <sys/wait.h>
#include <sys/vfs.h>
#include <openssl/evp.h>
#include <openssl/crypto.h>

#include "constants.h"
#include "vm.h"

#define MEDIA_PATH "/run/live/medium/.disk/hexenwerk-id"
#define NOTES_PATH "/usr/share/doc/radare2/analysis-notes.txt"
#define OVERLAY_MAGIC 0x794c7630L
#define ISO_MAGIC 0x9660L

/* Read a bounded file without silently accepting truncated input. */
static int read_file(const char *path, unsigned char *out,
                     size_t capacity, size_t *length)
{
    FILE *f = fopen(path, "rb");
    if (!f)
        return 0;

    size_t n = fread(out, 1, capacity, f);
    int extra = fgetc(f);
    int good = !ferror(f) && extra == EOF;
    fclose(f);

    if (!good)
        return 0;

    *length = n;
    return 1;
}

static int digest3(
    const void *a, size_t na,
    const void *b, size_t nb,
    const void *c, size_t nc,
    unsigned char out[32])
{
    EVP_MD_CTX *ctx = EVP_MD_CTX_new();
    unsigned int length = 0;
    if (!ctx)
        return 0;

    int good = EVP_DigestInit_ex(ctx, EVP_sha256(), NULL) == 1;
    if (good && na)
        good = EVP_DigestUpdate(ctx, a, na) == 1;
    if (good && nb)
        good = EVP_DigestUpdate(ctx, b, nb) == 1;
    if (good && nc)
        good = EVP_DigestUpdate(ctx, c, nc) == 1;
    if (good)
        good = EVP_DigestFinal_ex(ctx, out, &length) == 1;

    EVP_MD_CTX_free(ctx);
    return good && length == 32;
}

static int matches(const unsigned char *data, size_t length,
                   const unsigned char expected[32])
{
    unsigned char hash[32];
    if (!digest3(data, length, NULL, 0, NULL, 0, hash))
        return 0;
    return CRYPTO_memcmp(hash, expected, 32) == 0;
}

/* Designed for the live ISO booted as virtual optical media. */
static int live_environment(void)
{
    struct statfs root, medium;

    if (statfs("/", &root) != 0 ||
        statfs("/run/live/medium", &medium) != 0)
        return 0;

    return root.f_type == OVERLAY_MAGIC &&
           medium.f_type == ISO_MAGIC;
}

/*
 * Check this process for a tracer, then probe ptrace in a child.
 * Using a child avoids leaving the main process in TRACEME state.
 */
static int debugger_clear(void)
{
    FILE *f = fopen("/proc/self/status", "r");
    if (!f)
        return 0;

    char line[256];
    int tracer = -1;
    while (fgets(line, sizeof(line), f)) {
        if (sscanf(line, "TracerPid: %d", &tracer) == 1)
            break;
    }
    fclose(f);

    if (tracer != 0)
        return 0;

    pid_t child = fork();
    if (child < 0)
        return 0;

    if (child == 0) {
        long result = ptrace(PTRACE_TRACEME, 0, NULL, NULL);
        _exit(result == 0 ? 0 : 1);
    }

    int status = 0;
    pid_t result;
    do {
        result = waitpid(child, &status, 0);
    } while (result < 0 && errno == EINTR);

    return result == child && WIFEXITED(status) &&
           WEXITSTATUS(status) == 0;
}

static void print_decoy(void)
{
    for (size_t i = 0; i < sizeof(HW_DECOY_ENC); ++i)
        putchar(HW_DECOY_ENC[i] ^ 0xde);
    putchar('\n');
}

static int attune(void)
{
    unsigned char media[128], notes[16384];
    unsigned char master[32] = {0};
    unsigned char key_a[32] = {0}, key_b[32] = {0};
    unsigned char result[sizeof(HW_BLOB_A) + sizeof(HW_BLOB_B)] = {0};
    size_t media_len = 0, notes_len = 0;
    int exit_code = 1;

    if (!debugger_clear()) {
        print_decoy();
        return 0;
    }

    if (!read_file(MEDIA_PATH, media, sizeof(media), &media_len) ||
        !read_file(NOTES_PATH, notes, sizeof(notes), &notes_len)) {
        fputs("hexenwerk: reference profile unavailable\n", stderr);
        return 1;
    }

    if (!digest3(media, media_len, notes, notes_len,
                 HW_SALT, sizeof(HW_SALT), master))
        goto cleanup;

    unsigned char tag_a = 1, tag_b = 2;
    if (!digest3(master, sizeof(master), &tag_a, 1, NULL, 0, key_a) ||
        !digest3(master, sizeof(master), &tag_b, 1, NULL, 0, key_b))
        goto cleanup;

    int check_a = live_environment() &&
                  matches(media, media_len, HW_MEDIA_HASH);
    int check_b = matches(notes, notes_len, HW_PLANTED_HASH) &&
                  debugger_clear();

    int half_a = 0, half_b = 0;

    if (check_a) {
        half_a = hw_vm_decrypt(
            HW_BLOB_A, sizeof(HW_BLOB_A), key_a, HW_IV_A,
            result, sizeof(HW_BLOB_A)) == 0;
    }

    if (check_b) {
        half_b = hw_vm_decrypt(
            HW_BLOB_B, sizeof(HW_BLOB_B), key_b, HW_IV_B,
            result + sizeof(HW_BLOB_A), sizeof(HW_BLOB_B)) == 0;
    }

    if (half_a && half_b) {
        if (fwrite(result, 1, sizeof(result), stdout) == sizeof(result) &&
            putchar('\n') != EOF)
            exit_code = 0;
    } else {
        fputs("hexenwerk: inconsistent reference profile\n", stderr);
    }

cleanup:
    OPENSSL_cleanse(master, sizeof(master));
    OPENSSL_cleanse(key_a, sizeof(key_a));
    OPENSSL_cleanse(key_b, sizeof(key_b));
    OPENSSL_cleanse(result, sizeof(result));
    return exit_code;
}

/* Harmless functionality for the apparent forensics utility. */
static int scan(const char *path)
{
    FILE *f = fopen(path, "rb");
    if (!f) {
        perror(path);
        return 1;
    }

    unsigned char row[16];
    size_t offset = 0, count;

    while (offset < 256 &&
           (count = fread(row, 1, sizeof(row), f)) != 0) {
        printf("%08zx  ", offset);

        for (size_t i = 0; i < 16; ++i) {
            if (i < count)
                printf("%02x ", (unsigned int)row[i]);
            else
                printf("   ");
        }

        printf(" |");
        for (size_t i = 0; i < count; ++i)
            putchar(row[i] >= 32 && row[i] <= 126 ? row[i] : '.');
        puts("|");
        offset += count;
    }

    int failed = ferror(f);
    fclose(f);
    return failed ? 1 : 0;
}

static void help(void)
{
    puts("hexenwerk 1.0 - binary pattern inspection");
    puts("Usage: hexenwerk --scan FILE");
    puts("       hexenwerk --help");
    puts("       hexenwerk --version");
    puts("");
    puts("  --scan FILE   Preview the first 256 bytes as hex and ASCII.");
    puts("  --help        Show usage information.");
    puts("  --version     Show version.");
}

int main(int argc, char **argv)
{
    if (argc == 1 || (argc == 2 && !strcmp(argv[1], "--help"))) {
        help();
        return 0;
    }

    if (argc == 2 && !strcmp(argv[1], "--version")) {
        puts("hexenwerk 1.0");
        return 0;
    }

    if (argc == 3 && !strcmp(argv[1], "--scan"))
        return scan(argv[2]);

    if (argc == 2 && !strcmp(argv[1], "--attune"))
        return attune();

    fputs("hexenwerk: invalid arguments; use --help\n", stderr);
    return 2;
}
EOF
```

### 9.2 Copy inputs, compile, and exercise normal behavior — confirmed

```bash
sudo mkdir -p build/rootfs/tmp/hexenwerk-build
sudo cp src/hexenwerk.c src/vm.h src/constants.h   build/rootfs/tmp/hexenwerk-build/
```

```bash
sudo chroot build/rootfs /bin/sh -c '
cd /tmp/hexenwerk-build &&
gcc -std=c11 -O2 -Wall -Wextra -Werror   -fno-inline -fno-ipa-cp -fno-lto   -fstack-protector-strong -D_FORTIFY_SOURCE=2   -fPIE -pie -Wl,-z,relro,-z,now   hexenwerk.c -o hexenwerk -lcrypto
' 
```

```bash
sudo chroot build/rootfs /tmp/hexenwerk-build/hexenwerk --help
sudo chroot build/rootfs /tmp/hexenwerk-build/hexenwerk   --scan /usr/share/doc/radare2/analysis-notes.txt
sudo chroot build/rootfs /tmp/hexenwerk-build/hexenwerk --attune
```

Compilation succeeded with warnings treated as errors. Help and the 256-byte hex/ASCII preview worked. Hidden mode in the chroot returned:

```text
hexenwerk: reference profile unavailable
```

The media file had not been mounted at its live-runtime path.

## 10. Closing the no-key shortcut

**Problem discovered:** in the initial version, finding `--attune` via `strings` and running it in the live image would reveal the flag without reversing the VM. That did not meet the intended difficulty.

**Fix:** generate a random 16-byte unlock token; encrypt it in a VM blob; require its 32-character hexadecimal representation; include the token and encrypted unlock blob in both flag-key derivations. Patching the comparison alone then cannot provide the missing key material.

### 10.1 Exact source-update command — confirmed

Apply once to the initial sources above. The script verifies every replacement before writing either file.

```bash
python3 - <<'PY'
from pathlib import Path

generator_path = Path("src/flag_gen.py")
main_path = Path("src/hexenwerk.c")
generator = generator_path.read_text()
main = main_path.read_text()

def replace_once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit("Expected source text not found exactly once; no files changed.")
    return text.replace(old, new, 1)

generator = replace_once(
    generator,
    '''    key_a = sha(master + b"\\x01")
    key_b = sha(master + b"\\x02")''',
    '''    token_path = BASE / "private/unlock.bin"
    if not token_path.exists():
        token_path.write_bytes(secrets.token_bytes(16))
        token_path.chmod(0o600)
    token = token_path.read_bytes()
    if len(token) != 16:
        raise SystemExit("ERROR: unlock key must contain 16 bytes")

    key_lock = sha(master + b"\\x03")
    iv_lock = sha(salt + b"iv-lock")[:16]
    lock = encrypt(token, key_lock, iv_lock)
    if decrypt(lock, key_lock, iv_lock) != token:
        raise SystemExit("ERROR: unlock blob round-trip failed")

    key_a = sha(master + b"\\x01" + token + lock)
    key_b = sha(master + b"\\x02" + token + lock)'''
)

generator = replace_once(
    generator,
    '        "HW_SALT": salt,',
    '''        "HW_SALT": salt,
        "HW_LOCK": lock,
        "HW_IV_LOCK": iv_lock,
        "HW_TOKEN_HASH": sha(token),'''
)

main = replace_once(
    main,
    "static int attune(void)",
    "static int attune(const char *token_hex)"
)

main = replace_once(
    main,
    '''    int exit_code = 1;

    if (!debugger_clear())''',
    '''    int exit_code = 1;
    unsigned char token[16] = {0};
    unsigned char tag_a[17] = {1}, tag_b[17] = {2};

    if (strlen(token_hex) != 32 ||
        strspn(token_hex, "0123456789abcdefABCDEF") != 32) {
        fputs("hexenwerk: invalid profile key\\n", stderr);
        return 2;
    }

    for (size_t i = 0; i < sizeof(token); ++i) {
        unsigned int value = 0;
        if (sscanf(token_hex + i * 2, "%2x", &value) != 1)
            return 2;
        token[i] = (unsigned char)value;
    }
    memcpy(tag_a + 1, token, sizeof(token));
    memcpy(tag_b + 1, token, sizeof(token));

    if (!debugger_clear())'''.replace(
        'key\n"', 'key\\n"'
    )
)

main = replace_once(
    main,
    '''    unsigned char tag_a = 1, tag_b = 2;
    if (!digest3(master, sizeof(master), &tag_a, 1, NULL, 0, key_a) ||
        !digest3(master, sizeof(master), &tag_b, 1, NULL, 0, key_b))
        goto cleanup;''',
    '''    if (!matches(token, sizeof(token), HW_TOKEN_HASH)) {
        fputs("hexenwerk: inconsistent reference profile\\n", stderr);
        goto cleanup;
    }

    if (!digest3(master, sizeof(master), tag_a, sizeof(tag_a),
                 HW_LOCK, sizeof(HW_LOCK), key_a) ||
        !digest3(master, sizeof(master), tag_b, sizeof(tag_b),
                 HW_LOCK, sizeof(HW_LOCK), key_b))
        goto cleanup;'''.replace(
        'profile\n"', 'profile\\n"'
    )
)

main = replace_once(
    main,
    '''cleanup:
    OPENSSL_cleanse(master, sizeof(master));''',
    '''cleanup:
    OPENSSL_cleanse(token, sizeof(token));
    OPENSSL_cleanse(tag_a, sizeof(tag_a));
    OPENSSL_cleanse(tag_b, sizeof(tag_b));
    OPENSSL_cleanse(master, sizeof(master));'''
)

main = replace_once(
    main,
    '''    if (argc == 2 && !strcmp(argv[1], "--attune"))
        return attune();''',
    '''    if (argc == 3 && !strcmp(argv[1], "--attune"))
        return attune(argv[2]);'''
)

# Preserve the working versions outside the ISO.
for path in (generator_path, main_path):
    backup = Path("private") / (path.name + ".before-key")
    if not backup.exists():
        backup.write_bytes(path.read_bytes())

generator_path.write_text(generator)
main_path.write_text(main)
print("Updated generator and main program.")
PY
```

```bash
python3 src/flag_gen.py
sudo cp src/hexenwerk.c src/vm.h src/constants.h   build/rootfs/tmp/hexenwerk-build/
```

```bash
sudo chroot build/rootfs /bin/sh -c '
cd /tmp/hexenwerk-build &&
gcc -std=c11 -O2 -Wall -Wextra -Werror   -fno-inline -fno-ipa-cp -fno-lto   -fstack-protector-strong -D_FORTIFY_SOURCE=2   -fPIE -pie -Wl,-z,relro,-z,now   hexenwerk.c -o hexenwerk -lcrypto
' 
```

```bash
sudo chroot build/rootfs /tmp/hexenwerk-build/hexenwerk --attune
```

Generator checks passed, compilation succeeded, and invocation without a key now returned:

```text
hexenwerk: invalid arguments; use --help
```

The patch preserved pre-change sources as `private/flag_gen.py.before-key` and `private/hexenwerk.c.before-key`. It created `private/unlock.bin` without printing the key.

## 11. Retaining the unlock IV and testing the full recovery chain

### 11.1 Preserve otherwise-unused IV data — confirmed

The original executable never decrypts the unlock blob itself; it receives a supplied token. Therefore the compiler could drop the unreferenced unlock IV. Explicit retention preserves the intended solving path.

```bash
python3 - <<'PY'
from pathlib import Path

p = Path("src/flag_gen.py")
text = p.read_text()
old = '    return f"static const unsigned char {name}[{len(data)}] = {{{values}}};"'
new = '''    keep = " __attribute__((used))" if name == "HW_IV_LOCK" else ""
    return f"static const unsigned char {name}[{len(data)}]{keep} = {{{values}}};"'''

if text.count(old) != 1:
    raise SystemExit("Expected generator line not found; no changes made.")

p.write_text(text.replace(old, new, 1))
print("Unlock IV retention enabled.")
PY
```

```bash
python3 src/flag_gen.py
sudo cp src/hexenwerk.c src/vm.h src/constants.h   build/rootfs/tmp/hexenwerk-build/
```

```bash
sudo chroot build/rootfs /bin/sh -c '
cd /tmp/hexenwerk-build &&
gcc -std=c11 -O2 -Wall -Wextra -Werror   -fno-inline -fno-ipa-cp -fno-lto   -fstack-protector-strong -D_FORTIFY_SOURCE=2   -fPIE -pie -Wl,-z,relro,-z,now   hexenwerk.c -o hexenwerk -lcrypto
' 
```

### 11.2 Test unlock recovery, both halves, and binary contents — confirmed

This uses the shared C VM wrapper from section 8. The VM source did not change between these tests.

```bash
python3 - <<'PY'
import ctypes
import hashlib
from pathlib import Path
import re

base = Path.cwd()
header = (base / "src/constants.h").read_text()

def constant(name):
    match = re.search(
        rf"\b{re.escape(name)}\[\d+\][^=]*=\s*\{{([^}}]*)\}}",
        header,
    )
    if not match:
        raise RuntimeError(f"Missing constant: {name}")
    return bytes(int(x, 16) for x in re.findall(r"0x[0-9a-fA-F]+", match[1]))

def sha(data):
    return hashlib.sha256(data).digest()

# This wrapper was compiled in our earlier C VM test.
library = ctypes.CDLL(str(base / "build/vm-check.so"))
run = library.vm_check
pointer = ctypes.POINTER(ctypes.c_ubyte)
run.argtypes = [
    pointer, ctypes.c_size_t, pointer, pointer,
    pointer, ctypes.c_size_t,
]
run.restype = ctypes.c_int

def buffer(data):
    return (ctypes.c_ubyte * len(data)).from_buffer_copy(data)

def decrypt(cipher, key, iv):
    output = (ctypes.c_ubyte * len(cipher))()
    result = run(
        buffer(cipher), len(cipher), buffer(key),
        buffer(iv), output, len(output),
    )
    assert result == 0, "C VM execution failed"
    return bytes(output)

media = (base / "build/iso/.disk/hexenwerk-id").read_bytes()
notes = (
    base / "build/rootfs/usr/share/doc/radare2/analysis-notes.txt"
).read_bytes()

assert sha(media) == constant("HW_MEDIA_HASH")
assert sha(notes) == constant("HW_PLANTED_HASH")
master = sha(media + notes + constant("HW_SALT"))

lock = constant("HW_LOCK")
token = decrypt(lock, sha(master + b"\x03"), constant("HW_IV_LOCK"))

assert sha(token) == constant("HW_TOKEN_HASH")
assert token == (base / "private/unlock.bin").read_bytes()
print("Unlock key recovered through C VM: PASS")

recovered = b""
for label, tag in (("A", b"\x01"), ("B", b"\x02")):
    key = sha(master + tag + token + lock)
    recovered += decrypt(
        constant("HW_BLOB_" + label),
        key,
        constant("HW_IV_" + label),
    )

flag = (base / "private/flag.txt").read_bytes()
assert recovered == flag
print("Both flag halves recovered through C VM: PASS")

binary = (
    base / "build/rootfs/tmp/hexenwerk-build/hexenwerk"
).read_bytes()

for name in ("HW_LOCK", "HW_IV_LOCK", "HW_IV_A", "HW_IV_B"):
    assert constant(name) in binary, f"{name} missing from executable"
print("Required encrypted data and IVs retained: PASS")

assert flag not in binary, "Plaintext flag found in executable"
assert token not in binary, "Plaintext unlock key found in executable"
print("Plaintext flag and unlock key absent: PASS")
PY
```

All four reported checks passed:

```text
Unlock key recovered through C VM: PASS
Both flag halves recovered through C VM: PASS
Required encrypted data and IVs retained: PASS
Plaintext flag and unlock key absent: PASS
```

These were organizer tests using named constants, not independent reverse engineering of the stripped binary.

### 11.3 Final cryptographic relationships

```text
master   = SHA256(media_ascii || planted_file_bytes || salt)
key_lock = SHA256(master || 0x03)
iv_lock  = SHA256(salt || ASCII("iv-lock"))[:16]
lock     = ENCRYPT(unlock_token, key_lock, iv_lock)
key_a    = SHA256(master || 0x01 || unlock_token || lock)
key_b    = SHA256(master || 0x02 || unlock_token || lock)
iv_a     = SHA256(salt || ASCII("iv-A"))[:16]
iv_b     = SHA256(salt || ASCII("iv-B"))[:16]
```

The domain tags are single raw bytes. `unlock_token` is raw bytes in hashing, and hex text only at the command line. The flag split is 14 and 15 bytes. Encryption chains each byte to the previous ciphertext byte, seeded by `IV[0]`.

## 12. Installing the binary, launcher, and manual — confirmed

### 12.1 Install and strip

```bash
cd ~/Drive/witchers-sign
cp build/rootfs/tmp/hexenwerk-build/hexenwerk build/hexenwerk.unstripped
sudo install -m 0755 build/rootfs/tmp/hexenwerk-build/hexenwerk   build/rootfs/usr/bin/hexenwerk
sudo chroot build/rootfs strip --strip-all /usr/bin/hexenwerk
```

### 12.2 Launcher

```bash
cat > src/menu-launcher <<'EOF'
#!/bin/sh
/usr/bin/hexenwerk --help
printf '\nPress Enter to close this window.'
read -r answer
EOF
```

```bash
sudo install -D -m 0755 src/menu-launcher   build/rootfs/usr/lib/hexenwerk/menu-launcher
```

### 12.3 Menu entry

```bash
cat > src/hexenwerk.desktop <<'EOF'
[Desktop Entry]
Name=hexenwerk
Comment=Inspect binary patterns and hexadecimal data
Exec=/usr/lib/hexenwerk/menu-launcher
TryExec=/usr/bin/hexenwerk
Icon=utilities-terminal
Terminal=true
Type=Application
Categories=Utility;kali-respond;kali-resource-development;
StartupNotify=false
EOF
```

```bash
sudo install -D -m 0644 src/hexenwerk.desktop   build/rootfs/usr/share/applications/hexenwerk.desktop
```

### 12.4 Manual page

```bash
cat > src/hexenwerk.1 <<'EOF'
.TH HEXENWERK 1 "October 2026" "hexenwerk 1.0" "User Commands"
.SH NAME
hexenwerk \- inspect binary patterns
.SH SYNOPSIS
.B hexenwerk
.B --scan
.I FILE
.br
.B hexenwerk
.RB [ --help | --version ]
.SH DESCRIPTION
Hexenwerk displays a bounded preview of a binary file.
Each output row contains an offset, hexadecimal bytes, and an ASCII view.
Non-printable bytes appear as dots.
.SH OPTIONS
.TP
.BI "--scan " FILE
Display the first 256 bytes of FILE.
.TP
.B --help
Display usage information.
.TP
.B --version
Display the program version.
.SH NOTES
Reference profiles are tied to their distribution medium.
A profile must be interpreted using the same byte order and arithmetic
width as its associated analysis engine.
.SH EXIT STATUS
Zero indicates success. Nonzero indicates an input or processing error.
.SH SEE ALSO
.BR xxd (1),
.BR radare2 (1)
EOF
```

```bash
gzip -n -c src/hexenwerk.1 > build/hexenwerk.1.gz
sudo install -D -m 0644 build/hexenwerk.1.gz   build/rootfs/usr/share/man/man1/hexenwerk.1.gz

file build/rootfs/usr/bin/hexenwerk
sudo chroot build/rootfs /usr/bin/hexenwerk --version
```

Observed: stripped x86-64 PIE, dynamically linked; version `hexenwerk 1.0`. The posted ELF BuildID was `8f7db98285ed67ca70cd380374da313847ffb728`.

### 12.5 Verify the installed stripped copy

```bash
python3 - <<'PY'
from pathlib import Path
import re

binary = Path("build/rootfs/usr/bin/hexenwerk").read_bytes()
header = Path("src/constants.h").read_text()

for name in ("HW_LOCK", "HW_IV_LOCK", "HW_IV_A", "HW_IV_B"):
    match = re.search(
        rf"\b{name}\[\d+\][^=]*=\s*\{{([^}}]*)\}}", header
    )
    assert match, f"Missing constant: {name}"
    data = bytes(int(x, 16) for x in re.findall(r"0x[0-9a-fA-F]+", match[1]))
    assert data in binary, f"Stripped binary lost {name}"

assert Path("private/flag.txt").read_bytes() not in binary
assert Path("private/unlock.bin").read_bytes() not in binary
print("Installed binary: encrypted data retained; plaintext secrets absent.")
PY
```

The installed-binary check passed.

## 13. Cleanup and SquashFS rebuild

### 13.1 Remove temporary build inputs and caches — confirmed

```bash
sudo chroot build/rootfs apt-get clean
sudo rm -rf build/rootfs/tmp/hexenwerk-build
sudo rm -f build/rootfs/tmp/hexenwerk-build.list

if sudo test -e build/rootfs/etc/resolv.conf.hexenwerk-backup ||
   sudo test -L build/rootfs/etc/resolv.conf.hexenwerk-backup; then
    sudo mv -Tf build/rootfs/etc/resolv.conf.hexenwerk-backup       build/rootfs/etc/resolv.conf
fi

sudo umount -R build/rootfs/sys
sudo umount build/rootfs/proc
sudo umount -R build/rootfs/dev

findmnt -rn -o TARGET | awk -v root="$PWD/build/rootfs"   '$0 == root || index($0, root "/") == 1' 
```

All unmounts completed. The final `findmnt` filter returned no output. If reproducing the build and an unmount fails, resolve the mount before compression; do not package the bound host filesystems.

### 13.2 Refresh package metadata and compress — confirmed

```bash
cd ~/Drive/witchers-sign
sudo chroot build/rootfs dpkg-query -W   -f='${Package}\t${Version}\n' > build/filesystem.packages

sudo mksquashfs build/rootfs build/filesystem.squashfs   -noappend   -comp xz   -b 1M   -processors 4   -mem 512M

sudo unsquashfs -s build/filesystem.squashfs

sudo unsquashfs -cat build/filesystem.squashfs   usr/bin/hexenwerk > build/hexenwerk.from-squashfs

cmp build/rootfs/usr/bin/hexenwerk build/hexenwerk.from-squashfs   && echo "Packaged binary matches: PASS"
```

Reported filesystem:

| Item | Value |
| --- | --- |
| SquashFS | 4.0, xz compressed |
| Block size | 1,048,576 bytes |
| Filesystem size | 4,304,686,829 bytes |
| Inodes | 419,843 |
| Files | 335,567 |
| Directories | 36,867 |
| Symlinks | 47,400 |
| Device nodes | 9 |
| Hardlinks | 13 |

`Packaged binary matches: PASS` confirmed the binary extracted from the new SquashFS matched the installed source.

### 13.3 Replace the staged filesystem and inspect checksum metadata — confirmed

```bash
chmod u+w build/iso/live
sudo mv -f build/filesystem.squashfs   build/iso/live/filesystem.squashfs
sudo chmod 0644 build/iso/live/filesystem.squashfs
cp -f --remove-destination build/filesystem.packages   build/iso/live/filesystem.packages

ls -la build/iso/
ls -la build/iso/.disk/
find build/iso -maxdepth 2 -type f   \( -iname '*md5*' -o -iname '*sha256*' -o -name 'filesystem.size' \)   -print
```

The ISO had `md5sum.txt`, `sha256sum.txt`, and accompanying README files. No `filesystem.size` appeared. The root had `debian -> .`, so checksum traversal needed to avoid following directory symlinks.

## 14. Checksum generation and hybrid ISO rebuild

### 14.1 Regenerate both lists — confirmed

```bash
cd ~/Drive/witchers-sign
chmod u+w build/iso/md5sum.txt build/iso/sha256sum.txt

python3 - <<'PY'
from pathlib import Path
import hashlib
import os

root = Path("build/iso")
excluded = {
    "md5sum.txt",
    "sha256sum.txt",
    "isolinux/boot.cat",
    "isolinux/isolinux.bin",
    "boot/grub/i386-pc/eltorito.img",
}

files = []
for directory, dirs, names in os.walk(root, followlinks=False):
    dirs[:] = sorted(
        name for name in dirs
        if not (Path(directory) / name).is_symlink()
    )
    for name in sorted(names):
        path = Path(directory) / name
        relative = path.relative_to(root).as_posix()
        if path.is_symlink() or not path.is_file() or relative in excluded:
            continue
        files.append((relative, path))

with (root / "md5sum.txt").open("w") as md5_out, \
     (root / "sha256sum.txt").open("w") as sha_out:
    for relative, path in sorted(files):
        md5 = hashlib.md5()
        sha = hashlib.sha256()
        with path.open("rb") as source:
            while chunk := source.read(1024 * 1024):
                md5.update(chunk)
                sha.update(chunk)
        md5_out.write(f"{md5.hexdigest()}  ./{relative}\n")
        sha_out.write(f"{sha.hexdigest()}  ./{relative}\n")

print(f"Updated both checksum lists: {len(files)} files.")
PY
```

Result: **839 files** in each list. The lists exclude themselves and boot files that may be regenerated or patched. Symlinks are not followed.

### 14.2 Rebuild from the original ISO — confirmed

The command maps only changed files and replays the original recognized boot settings. It preserves the original boot-file paths and avoids remapping the entire extracted tree.

```bash
mkdir -p output

test ! -e output/witchers-sign.iso && xorriso   -abort_on FAILURE   -indev original/kali-linux-2026.2-live-amd64.iso   -outdev output/witchers-sign.iso   -overwrite on   -map build/iso/live/filesystem.squashfs /live/filesystem.squashfs   -map build/iso/live/filesystem.packages /live/filesystem.packages   -map build/iso/.disk/hexenwerk-id /.disk/hexenwerk-id   -map build/iso/md5sum.txt /md5sum.txt   -map build/iso/sha256sum.txt /sha256sum.txt   -boot_image any replay   -commit   -end
```

The command refuses to run if that output path already exists. For a future rebuild, deliberately choose a new output name or archive the previous ISO first.

Observed: xorriso replayed **19 boot-related commands**, copied the system area from the original image, and completed writing. It warned about the inherited `Kali Live` volume label’s naming compliance, but did not report a fatal failure.

### 14.3 Verify boot records and finished contents — confirmed

```bash
xorriso -indev output/witchers-sign.iso   -report_el_torito plain

mkdir -p build/verify-iso
sudo mount -o loop,ro output/witchers-sign.iso build/verify-iso

(
    cd build/verify-iso &&
    sha256sum --quiet -c sha256sum.txt &&
    echo "Finished ISO file checksums: PASS"
)

cmp build/iso/.disk/hexenwerk-id   build/verify-iso/.disk/hexenwerk-id   && echo "Challenge media ID: PASS"

sudo umount build/verify-iso

(
    cd output &&
    sha256sum witchers-sign.iso > witchers-sign.iso.sha256
)

ls -lh output/
```

Both BIOS and UEFI boot entries remained, with `/isolinux/isolinux.bin` and `/boot/grub/efi.img`. The user repeated the media-ID comparison; both executions passed.

```text
Finished ISO file checksums: PASS
Challenge media ID: PASS
```

`witchers-sign.iso` was displayed as **4.9 GB**; the checksum file was **84 bytes**. The actual whole-ISO SHA-256 value was written locally but not pasted into the conversation, so it is not invented here.

## 15. Live validation, BIOS decision, and debugger test

### 15.1 Obtain the organizer key on the builder — proposed, followed by successful-test report

```bash
cd ~/Drive/witchers-sign
python3 - <<'PY'
from pathlib import Path
print(Path("private/unlock.bin").read_bytes().hex())
PY
```

This key is private organizer material. It was not posted in the chat. Players recover it from the executable.

VM configuration was specified as Debian/Linux 64-bit, 4 GB RAM, 2 CPUs, ISO attached as optical media, Legacy BIOS, Secure Boot disabled, and no hard disk needed. Boot **Live system**, not the installer.

### 15.2 Commands inside live Kali

```bash
findmnt -n -o FSTYPE /
findmnt -n -o FSTYPE /run/live/medium
cat /run/live/medium/.disk/hexenwerk-id

hexenwerk --help
man hexenwerk
```

Press `q` to leave the man page. The menu launcher was also to be checked. Expected filesystem types were `overlay` and `iso9660`; the media ID was `2688c6c4863a405f9b3b37b41b92af4e`. The media file has no trailing newline.

Wrong-key test:

```bash
hexenwerk --attune 00000000000000000000000000000000
```

Expected: `hexenwerk: inconsistent reference profile`.

Correct-key test:

```bash
read -r -s -p "Organizer unlock key: " HW_KEY; printf '\n'
hexenwerk --attune "$HW_KEY"
unset HW_KEY
```

Expected real flag: `BluRange{ziREaeL_cUts_t0mc@t}`.

The user replied **“all as expected.”** This confirms the reported live validation at a summary level, rather than providing a full terminal transcript or screenshots.

### 15.3 Proposed `strace` check — not completed

```bash
strace -o /tmp/hexenwerk-trace.log   hexenwerk --attune 00000000000000000000000000000000
```

Expected decoy: `BluRange{silver_is_not_the_answer}`. The user reported that `strace` did not work and that installation reported package not found. No exact APT command or error output was supplied for that attempt; none is invented here.

### 15.4 Replacement debugger test with existing radare2 — proposed

```bash
r2 -d /usr/bin/hexenwerk --attune 00000000000000000000000000000000
```

```text
dc
q
```

At the radare2 prompt, `dc` continues execution and `q` exits. The expected decoy is the same. No successful output from this test was posted. A debugger permission error would not count as a passing decoy test.

### 15.5 UEFI test instructions — deliberately skipped

The proposed switch began with:

```bash
sudo poweroff
```

Then, while powered off:

- VirtualBox: Settings → System → Motherboard → Enable EFI.
- VMware Workstation: Settings → Options → Advanced → Firmware type → UEFI.

Labels may vary by version. Secure Boot was to remain disabled. Boot the same ISO in Live mode, then check:

```bash
if [ -d /sys/firmware/efi ]; then
    echo "UEFI boot: PASS"
else
    echo "Booted in BIOS mode"
fi

read -r -s -p "Organizer unlock key: " HW_KEY; printf '\n'
hexenwerk --attune "$HW_KEY"
unset HW_KEY
```

The user explicitly chose to skip UEFI validation. Final support therefore specifies **Legacy BIOS**. Retained UEFI boot entries are not evidence of a completed UEFI boot test.

## 16. Public description, upload files, and difficulty decisions

### 16.1 Published-description draft

> **The Witcher’s Sign**  
> **Category:** Misc  
> **Author:** tomcatfisher  
> **Flag format:** `BluRange{...}`
>
> A witcher’s medallion has surfaced in an unlikely place: a Kali Linux live image.
>
> Keep your wits sharp and find the hidden medallion. Its familiar hum conceals a secret.
>
> Find the medallion, understand its mechanism, and recover the true inscription.
>
> **Provided files:** `witchers-sign.iso`, `witchers-sign.iso.sha256`.
>
> If booting the supplied image, use a virtual machine in Legacy BIOS mode and select Live system. Recommended resources: 4 GB RAM and 2 CPU cores.
>
> Submit the complete flag in the format `BluRange{...}`.

The category changed from Reverse Engineering to Misc. The author changed from the earlier Viper label to **tomcatfisher**. The explicit hint about “a different kind of input” was removed. “Recover the true mechanism” was edited to “recover the true inscription” to avoid repetition and clarify the goal.

### 16.2 Upload list

Upload only:

- `~/Drive/witchers-sign/output/witchers-sign.iso`
- `~/Drive/witchers-sign/output/witchers-sign.iso.sha256`

Keep `src/`, `private/`, `build/`, the organizer writeup, and this development log private. A separate file host may be needed if the CTF platform does not accept a 4.9 GB upload.

Player download verification:

```bash
sha256sum -c witchers-sign.iso.sha256
```

### 16.3 Difficulty and rejected upgrades

Estimated difficulty was **6/10 overall**, provisional pending independent testing. Readable strings, standard SHA-256 calls, and the small VM make it approachable for an experienced reverse engineer. Suggested upgrades included moving more logic into the VM, shuffling opcodes, dependent VM stages, encoded paths, and a structured planted reference file. **None of these upgrades was implemented.** The user chose to keep the working version.

Booting cannot be enforced reliably with a standalone downloadable ISO. A hosted per-team environment with a runtime secret was discussed, but rejected for this version. Offline reconstruction remains valid.

An autonomous coding agent might solve the challenge from the ISO; this was a possibility assessment, not a measured benchmark. A fair test requires a fresh session with only the public files and a reproducible solver, not this conversation’s source knowledge.

## 17. Player-perspective analysis and solver commands

These were supplied after the build as a solve/writeup workflow. They are **proposed analysis steps**, not a completed independent solve transcript. The organizer writeup was saved separately as `The_Witchers_Sign_Writeup.md` with address and screenshot placeholders.

### 17.1 Prepare an isolated solve directory

```bash
mkdir -p ~/witchers-sign-solve
cd ~/witchers-sign-solve
cp ~/Drive/witchers-sign/output/witchers-sign.iso .
cp ~/Drive/witchers-sign/output/witchers-sign.iso.sha256 .
sha256sum -c witchers-sign.iso.sha256

xorriso -indev witchers-sign.iso -ls /
xorriso -indev witchers-sign.iso -ls /live
xorriso -osirrox on -indev witchers-sign.iso -extract / iso
sudo unsquashfs -d rootfs iso/live/filesystem.squashfs

grep -rilE 'medallion|witcher|hex|pattern'   rootfs/usr/share/applications   rootfs/usr/share/kali-menu/applications

cat rootfs/usr/share/applications/hexenwerk.desktop
cat rootfs/usr/lib/hexenwerk/menu-launcher
mkdir -p evidence
cp rootfs/usr/bin/hexenwerk evidence/hexenwerk
file evidence/hexenwerk
strings -a -t x evidence/hexenwerk   | tee evidence/hexenwerk-strings.txt

grep -Ei --   'attune|profile|/run/|/usr/|TracerPid|ptrace|SHA256|SHA256|sha256|BluRange'   evidence/hexenwerk-strings.txt
```

The duplicated `SHA256` alternative above was in the originally supplied command; it is harmless. Screenshot checkpoints: checksum, filesystem discovery, launcher discovery, relevant strings.

### 17.2 Record ELF data and inspect with radare2

```bash
cd ~/witchers-sign-solve
readelf -SW evidence/hexenwerk | tee evidence/sections.txt
readelf --dyn-syms -W evidence/hexenwerk | tee evidence/imports.txt
objdump -d -M intel evidence/hexenwerk > evidence/disassembly.txt
objdump -s -j .rodata evidence/hexenwerk > evidence/rodata.txt

grep -Ei 'ptrace|fork|waitpid|statfs|EVP_|CRYPTO_|fopen|sscanf'   evidence/imports.txt

r2 -e bin.relocs.apply=true -AA evidence/hexenwerk
```

```text
iI
ii
izz~attune
izz~hexenwerk-id
izz~analysis-notes
izz~TracerPid
afl
axt @ STRING_ADDRESS
pdf @ REFERENCE_ADDRESS
s REFERENCE_ADDRESS
pd 80
p8 32 @ BUFFER_ADDRESS
p8 16 @ BUFFER_ADDRESS
p8 14 @ BUFFER_ADDRESS
p8 15 @ BUFFER_ADDRESS
q
```

Uppercase address names are placeholders for real virtual addresses from this binary. Do not use file offsets from `strings -t x` as virtual addresses without translating them.

Recover the salt (32 bytes), encrypted unlock blob (16), its IV (16), token hash (32), flag blobs (14 and 15), and flag IVs (16 each). The actual addresses and random values were not supplied in the chat.

### 17.3 Originally supplied standalone solver

This solver is a decryption implementation, not an automatic constant extractor. It needs the buffers recovered from the executable. The later Markdown writeup adds optional-context explanations and an explicit token-hash check; this block preserves the originally supplied interactive solver.

```bash
cat > solve.py <<'PY'
#!/usr/bin/env python3
import hashlib
from pathlib import Path

def sha(data):
    return hashlib.sha256(data).digest()

def ask_hex(name, size):
    value = bytes.fromhex(input(f"{name} ({size} bytes, hex): ").strip())
    if len(value) != size:
        raise SystemExit(f"{name}: expected {size} bytes")
    return value

def decrypt(ciphertext, key, iv):
    previous = iv[0]
    plaintext = bytearray()

    for i, current in enumerate(ciphertext):
        plaintext.append(
            ((current - previous) & 0xff)
            ^ key[i % 32]
            ^ iv[i % 16]
        )
        previous = current

    return bytes(plaintext)

root = Path(input("Filesystem root [rootfs]: ").strip() or "rootfs")
medium = Path(input("ISO mount/extraction directory [iso]: ").strip() or "iso")

media = (medium / ".disk/hexenwerk-id").read_bytes()
notes = (root / "usr/share/doc/radare2/analysis-notes.txt").read_bytes()

salt = ask_hex("salt", 32)
lock = ask_hex("lock", 16)
iv_lock = ask_hex("iv_lock", 16)
blob_a = ask_hex("blob_a", 14)
iv_a = ask_hex("iv_a", 16)
blob_b = ask_hex("blob_b", 15)
iv_b = ask_hex("iv_b", 16)

master = sha(media + notes + salt)

token = decrypt(lock, sha(master + b"\x03"), iv_lock)
print("Recovered unlock key:", token.hex())

key_a = sha(master + b"\x01" + token + lock)
key_b = sha(master + b"\x02" + token + lock)

flag = decrypt(blob_a, key_a, iv_a)
flag += decrypt(blob_b, key_b, iv_b)

if not flag.startswith(b"BluRange{") or not flag.endswith(b"}"):
    raise SystemExit(
        "Flag format check failed; recheck constants and input files."
    )

print("Recovered flag:", flag.decode("ascii"))
PY
```

```bash
python3 solve.py
```

Use the default `rootfs` and `iso` directories offline. Screenshot the successful recovered key and flag only after actually supplying constants and running it.

Important correction to an earlier solve explanation: `iv_lock = SHA256(salt || "iv-lock")[:16]` is known from the organizer generator, but its label need not appear in the binary. A genuine binary-only solver must find or test the retained IV. Likewise the unlock tag `0x03` may need to be inferred or tested against the stored token hash; it is not automatically exposed by the runtime path.

### 17.4 Live solve route — proposed

```bash
findmnt -n -o TARGET,FSTYPE /
findmnt -n -o TARGET,FSTYPE /run/live/medium

grep -rilE 'medallion|witcher|hex|pattern'   /usr/share/applications   /usr/share/kali-menu/applications

cat /usr/share/applications/hexenwerk.desktop
cat /usr/lib/hexenwerk/menu-launcher
command -v hexenwerk
hexenwerk --help
file /usr/bin/hexenwerk

strings -a -t x /usr/bin/hexenwerk   | grep -Ei -- 'attune|profile|/run/|/usr/|TracerPid|ptrace|sha256'

r2 -e bin.relocs.apply=true -AA /usr/bin/hexenwerk
```

After static analysis, the debugger test is the radare2 command in section 15.4. To run the solver inside the live environment, save `solve.py` and enter `/` for filesystem root and `/run/live/medium` for ISO directory.

```bash
python3 solve.py

read -r -s -p "Recovered unlock key: " HW_KEY
printf '\n'
hexenwerk --attune "$HW_KEY"
unset HW_KEY
```

The recommended writeup route was offline analysis followed by one live invocation to demonstrate the recovered key. Offline extraction avoids boot and debugger checks, but it does not eliminate the core reverse-engineering work.

## 18. Final state, known limitations, and release checklist

### 18.1 Implemented versus proposed

| Feature | Final status |
| --- | --- |
| Custom Kali live ISO | Implemented and rebuilt |
| Plausible help, hex preview, menu entry, manual | Implemented |
| radare2 reference-file plant | Implemented |
| Stable media-ID file | Implemented |
| SHA-256-derived keys | Implemented |
| Eight-instruction VM | Implemented and organizer-tested |
| Two encrypted flag halves | Implemented |
| Random unlock token required by hidden mode | Implemented |
| Encrypted unlock token retained for recovery | Implemented |
| `TracerPid` and child `PTRACE_TRACEME` checks | Implemented; final traced demonstration not posted |
| Decoy flag on initial debugger-check failure | Implemented; final traced demonstration not posted |
| BIOS live flag recovery | Reported successful |
| UEFI boot entries | Retained |
| UEFI runtime validation | Deliberately skipped |
| Mandatory live boot | Not enforced; offline solve accepted |
| Ghidra planted file | Abandoned |
| `edu_banner.h` / anti-AI text | Proposed only, never created |
| Dedicated Makefile and `iso_plant.sh` | Proposed initially; manual commands used instead |
| Higher-difficulty 12–16 instruction VM | Discussed, not implemented |
| Independent binary-only solve | Still pending in the recorded session |

### 18.2 Rebuilding later

Preserve the random private inputs and media ID. If changing the planted file, flag, salt, token, or media identifier, rerun the generator and rebuild the binary. Source changes require compiling against the target filesystem’s libraries again. Install the updated binary, remove temporary build inputs, ensure all temporary mounts are unmounted, resquash, regenerate internal checksums, and build to a deliberately chosen output filename. Regenerate the outer ISO checksum after any ISO change.

The repeated compile commands and source patches are chronological steps, not an instruction to apply patches repeatedly to already-patched files. A new rebuild can use the final patched source directly.

### 18.3 Practical limits of the evidence

- Successful generator/C VM checks used organizer data; they do not establish independent discoverability.
- The plaintext-secret scan checked the executable, not every file in the entire extracted filesystem. Organizer directories stayed outside the ISO and the known temporary source directory was removed.
- This log does not contain the actual random salt, unlock token, generated constant bytes, or whole-ISO checksum, because those values were not posted.
- Live success was reported as “all as expected,” not captured here as a full terminal transcript.
- Debugger restrictions imposed by another host may cause the decoy path without an actual interactive debugger.
- The current half-check failure behavior is an error; the early proposal to print fake partial flags was not implemented.

### 18.4 Release record

- [x] Generator round-trip and planted-file match passed.
- [x] C VM recovered the original flag and rejected insufficient output capacity.
- [x] C VM recovered the final unlock token and both final flag halves.
- [x] Required IVs and encrypted data survived compilation and stripping.
- [x] Installed executable contained neither plaintext flag nor plaintext unlock token in the checked byte searches.
- [x] SquashFS extraction reproduced the installed executable exactly.
- [x] Finished ISO file checksums passed.
- [x] Media ID matched after ISO rebuild.
- [x] BIOS live behavior was reported successful.
- [ ] Capture final debugger-decoy behavior.
- [ ] Complete the binary-address table and independent solver execution.
- [ ] Add screenshots to the player-perspective writeup.
- [ ] Independently playtest difficulty using only the public ISO and description.

**Final real flag:** `BluRange{ziREaeL_cUts_t0mc@t}`


### Document reconstruction check

While preparing this log, the documented initial sources and both source patches were reconstructed in a separate temporary workspace. The initial and final C VM tests passed there, and the patched main program compiled with the recorded warning/error flags. This check used fresh random test inputs and the available local compiler/OpenSSL, so it validates the documented source sequence; it does not reproduce the original ISO byte-for-byte or add a new boot test. All 61 Bash blocks were syntax-checked.
