%define _target_os irix
%global debug_package %{nil}
Name:           viper-browser
Version:        0.5
Release:        3%{?dist}
Summary:        Qt web browser
License:        GPLv3
URL:            https://github.com/LeFroid/Viper-Browser
Source0:        %{name}-%{version}.tar.gz
Source1:        viper-browser.mips.bin
# Viper Browser 0.5 (a2e7fb8): Qt 5.13.2 needs explicit QStyle includes.
# Viper Browser 0.5 (a2e7fb8): IxQuick is discontinued, so use Google defaults.
# Viper Browser 0.5: bounded page-coordinate tile cache in WebView/Settings (viper-browser-tiling.patch).

BuildRequires:  gcc-c++
BuildRequires:  qt5-qtbase-devel
BuildRequires:  qt5-qtwebkit-devel
# Viper Browser 0.5: sgug IRIX provides qmake-qt5 through qt5-qtbase-devel; qt5-rpm-macros is unavailable.
#BuildRequires:  qt5-rpm-macros

%description
Viper is a web browser built with Qt.

%prep
%setup -q

%build
true

%install
%{__install} -D -m0755 %{SOURCE1} %{buildroot}%{_bindir}/viper-browser

%files
%{_bindir}/viper-browser
