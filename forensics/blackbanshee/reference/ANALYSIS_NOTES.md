# BlackBanshee analysis bundle

This folder contains all six files extracted from the supplied archive and the
exploratory scripts written during analysis. No genuine flag was verified.

## Archive verification

The supplied `b.zip` matched the checksum in `c.sha256`:

```text
bbc1a46a4d83ef1e45ff3f7969bf11c26a4f7614dc74ae9e929a669ee747cef6
```

## Findings

- The environment-table token is a documented decoy.
- Sequential LSB extraction from the eight padding bytes of each 64-byte slab
  yields a `BANS` record. XORing its compressed payload with the eight audit
  exit-code bytes and decompressing it yields a second explicitly labeled decoy.
- The filler bytes follow an LCG with multiplier 1103515245, increment 12345,
  and byte output `(state >> 16) & 255`.
- Comparing the reconstructed filler with the dump isolates 66 modified slabs
  beyond the sequential decoy. Their ordering and encryption remain unresolved.

## Scripts

- `solve.py`: sequential steganographic extraction and initial permutation probes.
- `noise.py`: filler-generator recovery and modified-slab identification.
- Other `.py` files: exploratory searches for the remaining ordering or encoding.
- `affine_bits.cpp`: an exploratory C++ search; it was not compiled or run.

These are investigation scripts, not a completed flag solver. Some searches can
take several minutes. Scripts containing NumPy imports require NumPy.

Several scripts retain the original Linux working paths:

```text
/tmp/opencode/blackbanshee/
/tmp/opencode/python-libs/
```

To reproduce the original layout, extract this ZIP under `/tmp/opencode/` and
run scripts from `/tmp/opencode/blackbanshee/` using Python 3. Alternatively,
adjust the hard-coded paths to your extraction directory. The temporary Python
dependency installation is not included in this bundle.
