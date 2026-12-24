# IRIX Cross-Compiler Build Recipe (mips-sgi-irix6.5, GCC 9.2.0 + Binutils 2.23.2)

Host: x86_64 Linux (fc31 VM, 4 CPU / 8 GB). Target: IRIX 6.5 n32.
Result: /home/ivan/irix-cross with working mips-sgi-irix6.5-{gcc,g++,as,ld,...}.

## 0. Prerequisites (host)

dnf install: gcc gcc-c++ gmp-devel mpfr-devel libmpc-devel flex bison \
  patch autoconf automake texinfo
texinfo is only needed to build docs; MAKEINFO=true also works to skip them.

Work areas (all under /home/ivan, never /tmp which is tmpfs):
  /home/ivan/cross/src          — upstream tarballs + patches
  /home/ivan/cross/binutils-build, /home/ivan/cross/gcc-build
  /home/ivan/cross/patches      — the two IRIX cross patches (below)
  /home/ivan/irix-root-copy     — (see step 2)
  /home/ivan/irix-sysroot       — the sysroot
  /home/ivan/irix-cross         — install prefix

## 1. Binutils 2.23.2

Upstream tarball (gnu.org) + sgug patches from sgug-rse/packages/binutils:
  binutils2_23.sgifixes.patch, binutils.sgirelinkfix.patch,
  binutils.ldirixn32paths.patch
All three apply cleanly with -p1 in the source root.

Configure + build + install:
  mkdir build && cd build
  ../src/binutils-2.23.2/configure --prefix=/home/ivan/irix-cross \
    --target=mips-sgi-irix6.5 \
    --disable-nls --disable-werror --disable-gdb --disable-sim \
    --with-sysroot=/home/ivan/irix-sysroot
  make -j4 MAKEINFO=true
  make install
The --with-sysroot is REQUIRED: without it ld refuses --sysroot at link
time ("this linker was not configured to use sysroot") and the gcc build
fails at target libgcc_s.

Verify: mips-sgi-irix6.5-ld --help lists elf32bmipn32 first;
assemble a test file with -mabi=n32, check ELF32 MSB MIPS N32 output.

## 2. Sysroot (/home/ivan/irix-sysroot)

Contents, in order applied (later overlays win):
 1. Full /usr, /lib, /lib32, /lib64, /etc from a staged IRIX 6.5 tree.
 2. OVERLAY: /usr/include and /usr/lib32 from a live IRIX 6.5 RSE host.
    Reason: the staged tree lacks C headers (no stdint.h); the RSE
    irix-stdint + compat headers (in /usr/sgug/include on the IRIX host)
    are what native RSE gcc uses, so the sysroot mirrors that setup.

Required contents check:
  usr/include/stdio.h usr/include/stdint.h usr/lib32/libc.so
  usr/lib32/libc.so.1 usr/lib32/crt1.o usr/lib32/crtn.o lib32/rld

CAUTION: the RSE overlay step can shadow real IRIX headers with
#include_next wrappers that break in a sysroot holding a single copy.
Known case: usr/include/math.h arrived as the 3.5KB RSE overlay with no
real math.h beneath it, failing every C++ TU that includes <math.h>
(#include_next: no include path; libstdc++ complex_io.lo: ::pow missing).
The original incremental build succeeded only because it configured
before the clobber; a from-scratch rebuild fails. Fix applied: sysroot
math.h is the real 33KB IRIX math.h (guard closes at line 1212) with the
RSE C99 additions merged after it under their own _SGUG_IRIX_MATH_H
guard, no #include_next. Overlay original kept alongside as
math.h.rse-overlay-bak; extras canon is temp/math-sgug-extras.h
(functional content verified identical to the overlay). After any
sysroot re-assembly, audit: grep -rl include_next usr/include must show
no C library header whose real counterpart is missing (the c++/9/* hits
are normal GCC-to-libc chaining).

## 3. GCC 9.2.0

Upstream gcc-9.2.0.tar.gz + sgug Patch2001-2003 (sgifixes + 2 libstdc++
fixes) applied with -p1, PLUS the two cross patches in
/home/ivan/cross/patches (verified byte-identical round-trip):

 - gcc-9.2.0-irix-cross-sysroot-crtpaths.patch
   WHAT: iris6.h STARTFILE_SPEC/ENDFILE_SPEC used absolute
   /usr/lib{32,64}/... crt paths; the driver does not sysroot absolute
   paths found via %s, so every target link failed with
   "cannot find /usr/lib32/mips3/crt1.o".
   FIX: relative subdir paths (mips3/crt1.o), resolved through the normal
   library search dirs, which ARE sysroot-aware. Native behavior is
   unchanged (same files found via /usr/lib32 search).
 - gcc-9.2.0-irix-crossconfig-host.patch
   WHAT: libstdc++-v3/crossconfig.m4 has no irix stanza, so configure
   aborts with "No support for this host/target combination".
   FIX: add a mips*-sgi-irix* stanza running the standard CHECK macros
   (link-only tests against the sysroot), no hardcoded HAVE_* defines.

Configure, build, install (fresh build dir). Regenerate libstdc++
configure with autoconf 2.69+ AFTER applying the crossconfig patch and
BEFORE running configure (the shipped configure is stale w.r.t. the
patched crossconfig.m4):
  cd gcc-9.2.0/libstdc++-v3 && autoconf && cd ../..
  ../src/gcc-9.2.0/configure --build=x86_64-pc-linux-gnu \
    --host=x86_64-pc-linux-gnu --target=mips-sgi-irix6.5 \
    --prefix=/home/ivan/irix-cross \
    --with-sysroot=/home/ivan/irix-sysroot \
    --with-build-sysroot=/home/ivan/irix-sysroot \
    --enable-languages=c,c++ --disable-multilib --with-abi=n32 \
    --disable-nls --disable-bootstrap \
    --disable-libgomp --disable-libitm --disable-libsanitizer \
    --disable-libvtv --disable-lto --disable-werror \
    --enable-checking=release
  make -j4
  make install

Deliberately disabled, with reasons:
 - multilib (n32-only matches native RSE gcc: -print-multi-lib is ".").
 - libgomp/libitm/sanitizer/libvtv: upstream auto-disables for irix
   (configure.tgt has no irix stanza); Qt does not need them.
 - LTO: needs a host-runnable plugin for the IRIX target; revisit only
   with a concrete use case.

## 4. Validation (compile on fc31, run on IRIX; all must print ok/exit 0)

  Test sources: hi.c, hicxx.cc, tpthread.c, texcept.cc (calls deep(6);
  the deep(5) original was off by one and exits 1 on any compiler),
  tatomic.c, tc.c, twchar.c, rtlib.cc + rtmain.cc, dlplug.cc + dlmain.cc.
  When validating a proof-prefix compiler, pass
  -B/home/ivan/irix-cross/mips-sgi-irix6.5/bin so the driver finds the
  cross as/ld (a production single-prefix install needs no -B).

  - C hello, C++ iostream, pthread_create/join (-pthread).
  - Exceptions + RTTI, including dynamic_cast across a DSO boundary
    (rtmain links v_rtlib.so with -rpath /tmp/sgug; place the .so there).
  - Static link (-static links clean; libc stays dynamic, no libc.a in
    sysroot), shared lib + dlopen (build plugin as libtriple.so, run
    dlmain where ./libtriple.so resolves), wchar conversion,
    libatomic fetch_add.
 - libpthread.so "not found" link warning is benign (resolves at runtime
   via n32 lib path); use -pthread for threaded code.
 - Missing .rld_map warning on crtbegin.o matches native RSE behavior;
   not a defect.

## 5. Layout of /home/ivan/irix-cross (install manifest)

  bin/mips-sgi-irix6.5-{gcc,g++,as,ld,ar,nm,objdump,readelf,strings,strip,...}
  lib/ + libexec/gcc/mips-sgi-irix6.5/9.2.0/  (host tools, cc1, specs)
  mips-sgi-irix6.5/lib32/                     (target libs: libgcc_s,
                                               libstdc++.so.6.0.27 + links,
                                               libatomic, crts)
  mips-sgi-irix6.5/include/                   (target headers: libstdc++ etc.)
  share/{man,info,locale}                     (docs; info skipped)

## 6. Reproducibility (proven)

  Wipe build dirs only (never sources or sysroot), re-run sections 1+3
  in order with the named patches. Proven result: from-scratch binutils
  build with zero errors; from-scratch gcc build + install whose file
  manifest matches the production gcc install exactly except binutils
  products (separate install) and 6 fixincludes header names that track
  sysroot header drift (X11 set). Both cross patches apply forward to
  pristine+sgug sources and reverse back cleanly; the iris6.h patch body
  is byte-identical to a machine-generated diff of the real trees.
  Section-4 matrix re-run with the proof compiler: all green on IRIX,
  including cross-DSO RTTI.
  Prerequisite: sysroot math.h must be the merged real+SGUG form (see
  section-2 CAUTION); a from-scratch build against the bare overlay
  fails in libstdc++ complex_io.lo.
