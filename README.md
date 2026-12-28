# sgug-ext

SGUG Ext is an add-on RPM repository for [sgug-rse](https://github.com/sgidevnet/sgug-rse), the Silicon Graphics User Group RPM Software Environment for IRIX 6.5.

It provides additional packages built with the SGUG IRIX cross-compilation toolchain, together with the matching source package inputs and cross-toolchain packages.

## Repository contents

- `packages/` — source package inputs following the sgug-rse layout: one directory per package containing the spec file, patches, and source archives.
- `sgug-ext.repo` — yum/tdnf repository definition to install into `/usr/sgug/etc/yum.repos.d/sgug-ext.repo`.
- `LICENSE` — project licensing information.

Binary packages and the cross-compilation toolchain are distributed as GitHub release assets:

- `sgug-ext-localrepo-0.1.tar.gz` — IRIX binary RPMs and generated repository metadata for extraction to `/usr/sgugextrepo`.
- `sgug-ext-cross-toolchain-0.1.tar.gz` — Fedora 31 host cross-compilation toolchain (GCC 9.2.0, binutils 2.23.2, IRIX 6.5 sysroot, and SGUG overlay) for building packages.

## Installing the repository on IRIX

The repository is an overlay on an existing sgug-rse installation. Install sgug-rse first, including its local repository configuration and `/usr/sgug/bin/tdnf`/yum.

Download `sgug-ext-localrepo-0.1.tar.gz` from the GitHub Releases page for this repository, then as root:

```shell
su -
cd /
gunzip -dc /path/to/sgug-ext-localrepo-0.1.tar.gz | tar xf -
cp /path/to/sgug-ext.repo /usr/sgug/etc/yum.repos.d/sgug-ext.repo
chown root:sys /usr/sgug/etc/yum.repos.d/sgug-ext.repo
```

Extracting the tarball from `/` creates:

```text
/usr/sgugextrepo/RPMS/mips/
/usr/sgugextrepo/RPMS/noarch/
/usr/sgugextrepo/repodata/
```

The installed `/usr/sgug/etc/yum.repos.d/sgug-ext.repo` is:

```ini
[sgugext]
name=SGUG Ext $releasever - $basearch
baseurl=file:///usr/sgugextrepo
enabled=1
metadata_expire=7d
repo_gpgcheck=0
type=rpm
gpgcheck=0
skip_if_unavailable=False
```

Refresh the package metadata and install packages. Root is required for tdnf/yum operations. You can use `/usr/sgug/bin/sgugshell` or add `/usr/sgug/bin` to your `PATH`:

```shell
/usr/sgug/bin/sgugshell
sudo tdnf makecache
sudo tdnf search java
sudo tdnf install java-1.8.0-openjdk
```

The `yum` command provided by sgug-rse is a wrapper/symlink for `tdnf` and can be used the same way:

```shell
sudo yum makecache
sudo yum install java-1.8.0-openjdk
```

## Included packages

The initial repository contains IRIX packages derived from these source packages:

```text
brotli
cups
hyphen
irix-math
irix-stdint
java-1.8.0-openjdk
kde-settings
libxkbcommon
llvm
nspr
nss
pngcrush
qt5
qt5-qtbase
qt5-qtdeclarative
qt5-qtscript
qt5-qtwebkit
qt5-qtxmlpatterns
quilt
ruby
viper-browser
woff2
xkeyboard-config
```

The `java-1.8.0-openjdk` package is an IRIX 6.5 n32 port of OpenJDK 8 and includes the HotSpot Server VM with the C2 JIT compiler, together with IRIX-specific runtime, networking, audio, and AWT/X11 support.

The IRIX repository tarball contains the binary RPMs from the canonical sgug-ext output tree (mips and noarch packages) and repository metadata under `/usr/sgugextrepo`.

## Cross-compilation toolchain

To build or rebuild SGUG Ext packages on a Fedora 31 x86_64 host, download `sgug-ext-cross-toolchain-0.1.tar.gz` from this repository's Releases page:

```shell
tar xzf sgug-ext-cross-toolchain-0.1.tar.gz
cd cross-toolchain
```

Follow `cross-toolchain/README.md` for installation and usage. The archive contains:

- `RPMS/` and `SRPMS/` for the IRIX 6.5 (mips-sgi-irix6.5) cross toolchain:
  - `binutils-mips-sgi-irix6.5-2.23.2-1.fc31.x86_64.rpm`
  - `gcc-mips-sgi-irix6.5-9.2.0-1.fc31.x86_64.rpm`
  - `gcc-mips-sgi-irix6.5-c++-9.2.0-1.fc31.x86_64.rpm`
  - `mips-sgi-irix6.5-sysroot-6.5-1.fc31.noarch.rpm`
  - `mips-sgi-irix6.5-sysroot-sgug-6.5-1.fc31.noarch.rpm`
- The matching source RPMs and provenance/validation notes in `README.md`.

The packaged binutils carries the IRIX non-primary GOT `R_MIPS_REL32` fix required by the JIT-off QtWebKit/CLoop work. The toolchain packages are Fedora host packages and are intentionally kept separate from the IRIX `/usr/sgugextrepo` yum repository.

## Building RPMs

Every spec under `packages/` embeds the IRIX 6.5 N32 target, OS/platform, filesystem prefix, and cross-toolchain macros, so no external rpm macro file or extra `rpmbuild` flags are required. With the cross toolchain and sysroot installed in the documented locations, build any package with the included helper:

```shell
./build-rpm.sh packages/java-1.8.0-openjdk/java-1.8.0-openjdk-irix.spec
```

The helper stages the package source inputs into a writable topdir (`.rpmbuild/` by default, or `RPMBUILD_TOPDIR=/path`) and invokes standard `rpmbuild -ba --nocheck`. Outputs are written under that topdir's `RPMS/` and `SRPMS/` directories.

## Source package layout

Each directory under `packages/` is a complete source package input directory, matching the sgug-ext canonical source layout. For example:

```text
packages/java-1.8.0-openjdk/
  java-1.8.0-openjdk-irix.spec
  jdk8u272-b10.tar.gz
  openjdk8-irix.patch
packages/llvm/
  llvm.spec
  llvm-5.0.2.src.tar.xz
  llvm-5.0.2-irix.patch
  llvm-config
  llvm-irix-compat.h
  llvm-irix-toolchain.cmake
```

These inputs are provided for auditing, reproducibility, and rebuilding with the cross-compilation toolchain. Build outputs are not stored in this git repository; published binary packages are distributed through the release local-repository archive.

## Licensing

It is intended that any Fedora `.spec` files listed here remain under their original Fedora/upstream licenses as described in the sgug-rse licensing policy. Modifications made for sgug-ext follow the sgug-rse project convention and are licensed under GPLv3. See `LICENSE` for the project license text.

## Provenance

SGUG Ext is an overlay project for sgug-rse and IRIX 6.5. The packages here were built for the IRIX 6.5 n32 environment using the SGUG cross-compilation toolchain and follow the sgug-rse package/source layout conventions.
