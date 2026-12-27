# The Witcher’s Sign — Organizer Writeup

| Field | Detail |
| --- | --- |
| Event | BluRange CTF |
| Category | Misc |
| Author | tomcatfisher |
| Difficulty | Approximately 6/10; independent playtesting pending |
| Distribution | `witchers-sign.iso` and `witchers-sign.iso.sha256` |
| Supported live environment | x86-64 virtual machine, Legacy BIOS |
| Flag | `BluRange{ziREaeL_cUts_t0mc@t}` |

> **Organizer draft — contains spoilers.** This document describes the implemented challenge using the source and test results recorded during construction. It includes a player-facing solve workflow, but is not a claim that an independent binary-only solve has already been completed. Exact binary addresses and random constant values must be filled in from the released executable. Screenshot placeholders are intentional. BIOS live execution and organizer recovery tests passed; UEFI testing was deliberately skipped. The debugger demonstration below remains an expected result until captured.

## 1. Challenge description

A witcher’s medallion has surfaced in an unlikely place: a Kali Linux live image.

Keep your wits sharp and find the hidden medallion. Its familiar hum conceals a secret.

Find the medallion, understand its mechanism, and recover the true inscription.

Provided files:

- `witchers-sign.iso`
- `witchers-sign.iso.sha256`

If booting the supplied image, use a virtual machine in Legacy BIOS mode and select **Live system**. Recommended resources: 4 GB RAM and 2 CPU cores.

Submit the complete flag in the format `BluRange{...}`.

## 2. Solution overview

The ISO contains a custom binary named `hexenwerk`, disguised as a binary inspection utility. Its documented scan function previews the first 256 bytes of a file. Its hidden `--attune` mode expects a 32-character hexadecimal string representing a 16-byte unlock key.

The hidden mode uses a media identifier, a planted reference file, and an embedded salt to derive a master key. A small virtual machine implements chained byte decryption. An encrypted unlock blob provides the key needed to decrypt two separate flag halves.

There are two valid approaches:

1. Extract the ISO and recreate the decryption offline.
2. Boot the ISO, reverse the installed binary, recover the key, and invoke the original tool.

Booting is not cryptographically necessary. All required inputs are present in the downloadable image. Live-filesystem and debugger checks constrain the original program, not an independent solver.

## 3. Start from the distributed files

Use a separate working directory. For a genuine solve, do not consult the organizer’s `src/`, `private/`, or unstripped build artifacts.

```bash
mkdir -p ~/witchers-sign-solve
cd ~/witchers-sign-solve
```

Place the downloaded ISO and checksum file in this directory, then verify:

```bash
sha256sum -c witchers-sign.iso.sha256
```

Expected:

```text
witchers-sign.iso: OK
```

**Screenshot 1:** Capture the command and successful verification.

## 4. Inspect and extract the ISO

```bash
xorriso -indev witchers-sign.iso -ls /
xorriso -indev witchers-sign.iso -ls /live
```

The `/live` directory contains `filesystem.squashfs`, which holds the live system’s filesystem.

```bash
xorriso -osirrox on -indev witchers-sign.iso -extract / iso
sudo unsquashfs -d rootfs iso/live/filesystem.squashfs
```

**Screenshot 2:** Capture the ISO listing showing `filesystem.squashfs` and the extraction summary.

## 5. Locate the unfamiliar utility

Application launchers provide a smaller initial search surface than every executable on the image. A heuristic search can identify candidate inspection tools:

```bash
grep -rilE 'medallion|witcher|hex|pattern' \
  rootfs/usr/share/applications \
  rootfs/usr/share/kali-menu/applications
```

This may return several legitimate tools. Investigate unfamiliar entries rather than treating every match as proof.

```bash
cat rootfs/usr/share/applications/hexenwerk.desktop
cat rootfs/usr/lib/hexenwerk/menu-launcher
```

The desktop entry launches `/usr/lib/hexenwerk/menu-launcher`, which invokes `/usr/bin/hexenwerk --help`.

Copy the executable into an evidence directory:

```bash
mkdir -p evidence
cp rootfs/usr/bin/hexenwerk evidence/hexenwerk
file evidence/hexenwerk
```

The built executable is a stripped x86-64 Linux PIE executable, dynamically linked.

**Screenshot 3:** Capture the desktop entry, launcher, and ELF identification.

## 6. Triage strings and imports

```bash
strings -a -t x evidence/hexenwerk > evidence/hexenwerk-strings.txt

grep -Ei -- 'attune|profile|/run/|/usr/|TracerPid|ptrace|sha256|BluRange' \
  evidence/hexenwerk-strings.txt

readelf -SW evidence/hexenwerk > evidence/sections.txt
readelf --dyn-syms -W evidence/hexenwerk > evidence/imports.txt

grep -Ei 'ptrace|fork|waitpid|statfs|EVP_|CRYPTO_|fopen|sscanf' \
  evidence/imports.txt

objdump -d -M intel evidence/hexenwerk > evidence/disassembly.txt
objdump -s -j .rodata evidence/hexenwerk > evidence/rodata.txt
```

Relevant clues include:

- The undocumented `--attune` argument.
- `/run/live/medium/.disk/hexenwerk-id`.
- `/usr/share/doc/radare2/analysis-notes.txt`.
- `/proc/self/status` and `TracerPid`.
- OpenSSL EVP hashing functions.
- `statfs`, `ptrace`, `fork`, and `waitpid`.

These observations suggest runtime inputs, environment checks, and cryptographic processing. They do not by themselves explain the full decryption.

**Screenshot 4:** Capture the relevant strings and imports.

## 7. Follow references in radare2

```bash
r2 -e bin.relocs.apply=true -AA evidence/hexenwerk
```

Inside radare2:

```text
iI
ii
izz~attune
izz~hexenwerk-id
izz~analysis-notes
izz~TracerPid
afl
```

Use the virtual address displayed by `izz` to find cross-references:

```text
axt @ STRING_ADDRESS
pdf @ REFERENCE_ADDRESS
```

Replace the uppercase placeholders with actual hexadecimal addresses from this binary. They are not literal radare2 identifiers. The offsets from `strings -t x` are file offsets; do not confuse them with radare2 virtual addresses.

If function analysis is incomplete:

```text
s REFERENCE_ADDRESS
pd 80
```

Follow the hidden-argument branch into its handler. The source-established behavior is:

1. Require exactly 32 hexadecimal characters.
2. Decode them into 16 bytes.
3. Check for tracing.
4. Read the media identifier and planted file.
5. Derive the master key and validate the supplied token hash.
6. Derive distinct keys for the two flag halves.
7. Execute the VM for each half when its checks pass.
8. Print the concatenated result only when both VM executions succeed.

**Screenshot 5:** Capture cross-references and the hidden-mode argument validation.

## 8. Understand environment checks and the decoy

The live-environment check uses `statfs` on `/` and `/run/live/medium`:

| Constant | Expected filesystem |
| --- | --- |
| `0x794c7630` | Overlay filesystem |
| `0x9660` | ISO9660 |

Debugger detection checks `TracerPid` in `/proc/self/status` and probes `PTRACE_TRACEME` in a child process. Failure of the initial debugger check prints the decoy:

```text
BluRange{silver_is_not_the_answer}
```

The decoy bytes are stored XOR-obfuscated with `0xde`.

The first flag half requires the live-environment check and the expected media hash. The second requires the expected planted-file hash and another debugger check. If a half is unavailable, the current implementation reports an inconsistent profile; it does not print a partial flag.

An offline solver can omit these execution checks and operate on the same input bytes.

**Screenshot 6:** Capture the filesystem comparisons or debugger checks in disassembly.

## 9. Identify the external inputs

```bash
cat iso/.disk/hexenwerk-id
printf '\n'
cat rootfs/usr/share/doc/radare2/analysis-notes.txt
sha256sum rootfs/usr/share/doc/radare2/analysis-notes.txt
```

The constructed build uses this 32-byte ASCII media identifier:

```text
2688c6c4863a405f9b3b37b41b92af4e
```

The planted file’s SHA-256 is:

```text
88480d9df93407093dfc7e5f8ec033be0703e8433b6432cbc257e265f8a3426d
```

Read the exact bytes from both files. Do not hex-decode the media identifier, normalize whitespace, or strip the planted file’s trailing newline.

The key derivation is:

```text
master = SHA256(media_bytes || planted_file_bytes || salt)
```

Here `||` means byte concatenation. The embedded salt is 32 raw bytes.

**Screenshot 7:** Capture the input files and planted-file hash.

## 10. Reverse the bytecode interpreter

The VM has eight 32-bit registers and four-byte instructions:

```text
opcode, a, b, c
```

| Opcode | Meaning |
| --- | --- |
| `0x31` LOAD | `r[a] = bank[b][r[c] % bank_length[b]]` |
| `0x72` STORE | Write the low byte of `r[a]` at output index `r[b]`; enforce sequential writes |
| `0x19` XOR | `r[a] ^= r[b]` |
| `0xa4` SUB | `r[a] = (r[a] - r[b]) & 0xff` |
| `0x58` MOV | `r[a] = r[b]` |
| `0xc3` ADD | `r[a] = r[b] + c`, using unsigned register arithmetic |
| `0x86` JLT | Jump to instruction index `c` if `r[a] < r[b]` |
| `0xef` HALT | Succeed only if the expected output length was written |

The input banks contain ciphertext, a 32-byte key, and a 16-byte IV. Register 6 begins with `IV[0]`; register 7 contains the ciphertext length.

Following the bytecode yields this decryption:

```text
previous = IV[0]
for i in range(len(ciphertext)):
    plaintext[i] = ((ciphertext[i] - previous) & 0xff) \
                   XOR key[i % 32] XOR IV[i % 16]
    previous = ciphertext[i]
```

The previous value is the previous **ciphertext** byte, not plaintext.

**Screenshot 8:** Capture the dispatcher and decoded loop.

## 11. Recover the embedded buffers

Names below are explanatory labels from the organizer implementation. The stripped binary does not preserve the original C names.

| Label | Length | Address in released binary |
| --- | ---: | --- |
| `salt` | 32 | TODO: recover |
| `lock` | 16 | TODO: recover |
| `iv_lock` | 16 | TODO: recover |
| `token_hash` | 32 | TODO: recover |
| `blob_a` | 14 | TODO: recover |
| `iv_a` | 16 | TODO: recover |
| `blob_b` | 15 | TODO: recover |
| `iv_b` | 16 | TODO: recover |

Follow pointers passed to the hashing helper, comparison helper, and VM. Dump buffers with the correct lengths:

```text
p8 32 @ BUFFER_ADDRESS
p8 16 @ BUFFER_ADDRESS
p8 14 @ BUFFER_ADDRESS
p8 15 @ BUFFER_ADDRESS
```

The unlock IV was explicitly retained during compilation but is not normally referenced by the executable. It must be identified among constants and validated using the token hash. The organizer generation formula is:

```text
iv_lock = SHA256(salt || ASCII("iv-lock"))[:16]
```

**Important:** that generation formula and its label need not be visible in the released executable. A binary-only solver must identify the retained IV or test candidates; the formula above is organizer context, not a claimed disassembly finding.

Similarly, the unlock key uses a one-byte domain tag:

```text
key_lock = SHA256(master || 0x03)
token = VM_DECRYPT(lock, key_lock, iv_lock)
```

The executable uses tags `0x01` and `0x02` for the flag halves. The unused unlock-decryption routine is absent. Testing one-byte domain tags and validating `SHA256(token)` against the stored token hash is a possible route to establish `0x03`; capture that recovery if used in the final writeup.

**Screenshot 9:** Capture buffer addresses, bytes, and the successful token-hash validation. Fill the address table before presenting this as a fully reproduced binary-only solve.

## 12. Derive the flag keys

After recovering the 16-byte token:

```text
key_a = SHA256(master || 0x01 || token || lock)
key_b = SHA256(master || 0x02 || token || lock)

part_a = VM_DECRYPT(blob_a, key_a, iv_a)
part_b = VM_DECRYPT(blob_b, key_b, iv_b)
flag = part_a || part_b
```

Tags are single binary bytes, not the ASCII characters `1`, `2`, or `3`. The token is also raw bytes in these formulas. Its hexadecimal form is used only for the tool’s command-line argument.

This explains why bypassing the token comparison alone does not supply the key material needed to decrypt the correct flag.

## 13. Offline solver

Save the following as `solve.py` in the solve directory. It requires constants recovered from the executable; it does not automatically discover addresses. Enter `token_hash` to verify the unlock stage independently.

```python
#!/usr/bin/env python3
import hashlib
from pathlib import Path


def sha(data):
    return hashlib.sha256(data).digest()


def ask_hex(name, size):
    try:
        value = bytes.fromhex(input(f"{name} ({size} bytes, hex): ").strip())
    except ValueError:
        raise SystemExit(f"{name}: invalid hexadecimal input")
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


def main():
    root = Path(input("Filesystem root [rootfs]: ").strip() or "rootfs")
    medium = Path(input("ISO directory [iso]: ").strip() or "iso")

    media = (medium / ".disk/hexenwerk-id").read_bytes()
    notes = (root / "usr/share/doc/radare2/analysis-notes.txt").read_bytes()

    salt = ask_hex("salt", 32)
    lock = ask_hex("lock", 16)
    iv_lock = ask_hex("iv_lock", 16)
    token_hash = ask_hex("token_hash", 32)
    blob_a = ask_hex("blob_a", 14)
    iv_a = ask_hex("iv_a", 16)
    blob_b = ask_hex("blob_b", 15)
    iv_b = ask_hex("iv_b", 16)

    master = sha(media + notes + salt)
    token = decrypt(lock, sha(master + b"\x03"), iv_lock)
    if sha(token) != token_hash:
        raise SystemExit("Unlock hash mismatch; recheck inputs and constants.")
    print("Unlock hash: PASS")
    print("Recovered unlock key:", token.hex())

    key_a = sha(master + b"\x01" + token + lock)
    key_b = sha(master + b"\x02" + token + lock)
    flag = decrypt(blob_a, key_a, iv_a) + decrypt(blob_b, key_b, iv_b)

    if not flag.startswith(b"BluRange{") or not flag.endswith(b"}"):
        raise SystemExit("Flag format mismatch; recheck the flag buffers.")
    print("Recovered flag:", flag.decode("ascii"))


if __name__ == "__main__":
    main()
```

Run:

```bash
python3 solve.py
```

Accept `rootfs` and `iso` as the directories for the offline path. Paste raw hexadecimal bytes without addresses or `0x` prefixes.

Expected final line:

```text
Recovered flag: BluRange{ziREaeL_cUts_t0mc@t}
```

**Screenshot 10:** Capture token-hash verification and recovered flag. The final script’s exact-input run is pending entry of the recovered constants; earlier organizer tests verified the same decryption chain through the C VM.

## 14. Alternative path: boot the live image

### 14.1 VM setup

Attach `witchers-sign.iso` as optical media. Use Legacy BIOS, 4 GB RAM, and 2 CPU cores. Select **Live system**. A virtual hard disk is unnecessary for this test.

### 14.2 Confirm the runtime environment

Inside live Kali:

```bash
findmnt -n -o TARGET,FSTYPE /
findmnt -n -o TARGET,FSTYPE /run/live/medium
cat /run/live/medium/.disk/hexenwerk-id
printf '\n'
```

Expected filesystem types are `overlay` and `iso9660`.

**Live screenshot 1:** Capture the environment checks.

### 14.3 Find and inspect the installed tool

```bash
grep -rilE 'medallion|witcher|hex|pattern' \
  /usr/share/applications /usr/share/kali-menu/applications

cat /usr/share/applications/hexenwerk.desktop
cat /usr/lib/hexenwerk/menu-launcher
command -v hexenwerk
hexenwerk --help
file /usr/bin/hexenwerk
man hexenwerk
```

Press `q` to leave the manual.

```bash
strings -a -t x /usr/bin/hexenwerk \
  | grep -Ei -- 'attune|profile|/run/|/usr/|TracerPid|ptrace|sha256'

r2 -e bin.relocs.apply=true -AA /usr/bin/hexenwerk
```

Follow the same reference tracing and VM analysis as the offline route.

**Live screenshot 2:** Capture the tool’s help and hidden-command discovery.

### 14.4 Observe the debugger decoy

After exiting static-analysis radare2, start a debug session:

```bash
r2 -d /usr/bin/hexenwerk --attune 00000000000000000000000000000000
```

At the radare2 prompt:

```text
dc
```

Expected output:

```text
BluRange{silver_is_not_the_answer}
```

Exit with `q`. If execution stops before the handler, inspect the stop reason before continuing. A ptrace permission error is not successful verification of the decoy path.

**Live screenshot 3:** Capture the actual debug session and decoy if observed. This test uses radare2 already included in the image; installing `strace` is unnecessary.

### 14.5 Recover the key and invoke the original binary

Save the solver from section 13 inside the VM. When prompted for directories, use:

```text
Filesystem root: /
ISO directory: /run/live/medium
```

Supply constants recovered from the installed binary. Then use the recovered token:

```bash
read -r -s -p "Recovered unlock key: " HW_KEY
printf '\n'
hexenwerk --attune "$HW_KEY"
unset HW_KEY
```

Expected:

```text
BluRange{ziREaeL_cUts_t0mc@t}
```

For comparison, outside the debugger an incorrect key should fail:

```bash
hexenwerk --attune 00000000000000000000000000000000
```

Expected:

```text
hexenwerk: inconsistent reference profile
```

**Live screenshot 4:** Capture the original program displaying the real flag with the recovered key.

## 15. Why the offline route works

The media identifier and planted file are distributed with the ISO. The salt, ciphertexts, and required IVs are embedded in the executable. SHA-256 derives keys deterministically from those inputs.

The environment checks do not introduce a secret unavailable offline. Reimplementing the VM and key derivation therefore permits recovery without running the original binary or satisfying its filesystem checks.

## 16. Final flag

```text
BluRange{ziREaeL_cUts_t0mc@t}
```

## 17. Organizer completion checklist

- [x] Generator encryption/decryption round-trip passed.
- [x] C VM recovery of the unlock key and both flag halves passed using organizer constants.
- [x] Required encrypted buffers and IVs survived stripping.
- [x] Plaintext flag and unlock key were absent from the checked executable.
- [x] Rebuilt ISO file checksums and media identifier passed verification.
- [x] BIOS live execution returned the expected flag with the organizer key, as reported during testing.
- [ ] Record the actual binary addresses and constant bytes from the distributed executable.
- [ ] Reproduce the unlock-key discovery without organizer inputs.
- [ ] Run the included solver with those recovered constants.
- [ ] Capture the debugger-decoy test result.
- [ ] Add the screenshots listed above.
- [ ] Have an independent tester solve using only the distributed files.

UEFI validation was intentionally skipped and is not claimed. Keep this spoiler document and all organizer material private until the intended publication date.
