Name: irix-math
Version: 1.0
# Add C99 macros for Qt tinycbor which needs INFINITY and NAN.
Release: 2.sgug
Summary: C99 math header for IRIX 6.5
License: Public Domain
BuildArch: noarch
Prefix: /usr/sgug
Source0: math.h

%description
Central C99 math header for IRIX 6.5 for use under /usr/sgug.
System math.h predates C99, this header unblocks C99 builds.

%install
mkdir -p %{buildroot}%{_prefix}/include
cp %{_sourcedir}/math.h %{buildroot}%{_prefix}/include/

%files
/usr/sgug/include/math.h
