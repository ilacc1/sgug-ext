Name: irix-stdint
Version: 1.0
Release: 1.sgug
Summary: C99 stdint header for IRIX 6.5
License: Public Domain
BuildArch: noarch
Prefix: /usr/sgug
Source0: stdint.h

%description
Central C99 stdint header for IRIX 6.5 for use under /usr/sgug.
No system stdint ships here, this header unblocks C99 builds.

%install
mkdir -p %{buildroot}%{_prefix}/include
cp %{_sourcedir}/stdint.h %{buildroot}%{_prefix}/include/

%files
%{_prefix}/include/stdint.h
